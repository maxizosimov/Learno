import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import harness  # noqa: E402
import import_bank  # noqa: E402
from bank import companies, constraints, convert, drills, mutate, verify  # noqa: E402


def make_row(**changes):
    """A made-up question in the question set's format."""
    tests = [([1, 2, 3], 6), ([4], 4), ([1, 1], 2), ([5, 6], 11), ([2, 2, 2], 6), ([9, 1], 10), ([7], 7)]
    row = {
        "task_id": "add-them-up",
        "difficulty": "Easy",
        "tags": "['Array', 'Math']",
        "problem_description": (
            "Given an array nums, return the sum.\n\n \nExample 1:\n\nInput: nums = [1,2,3]\nOutput: 6\n\n \n"
            "Constraints:\n\n1 <= nums.length <= 3\n1 <= nums[i] <= 10^1\n"
        ),
        "starter_code": "class Solution:\n    def addUp(self, nums: List[int]) -> int:\n        ",
        "completion": "class Solution:\n    def addUp(self, nums: List[int]) -> int:\n        return sum(nums)",
        "test": "def check(candidate):\n" + "".join(f"    assert candidate(nums = {n}) == {e}\n" for n, e in tests),
    }
    return {**row, **changes}


def test_convert_makes_a_question_the_harness_accepts():
    q = convert.convert(make_row())
    assert q["meta"]["method"] == "addUp" and q["meta"]["category"] == "Math & Geometry"
    assert harness.run_solution(q["solution"], q["meta"], q["tests"])["status"] == "Accepted"
    assert harness.run_solution(q["starter"], q["meta"], q["tests"])["status"] == "Wrong Answer"


def test_visible_tests_are_the_questions_own_examples():
    visible = [t for t in convert.convert(make_row())["tests"] if not t.get("hidden")]
    assert [t["input"] for t in visible] == [{"nums": [1, 2, 3]}]


def test_inputs_that_break_the_constraints_are_dropped():
    test = make_row()["test"] + "    assert candidate(nums = [1, 1, 1, 1]) == 4\n    assert candidate(nums = [11]) == 11\n"
    inputs = [t["input"]["nums"] for t in convert.convert(make_row(test=test))["tests"]]
    assert [1, 1, 1, 1] not in inputs and [11] not in inputs and len(inputs) == 7


def test_lost_powers_are_restored():
    text = "Answer modulo 109 + 7.\nConstraints:\n\n1 <= n <= 2 * 105\n-231 <= x <= 231 - 1\n1 <= k <= 100\n1 <= m <= 1000"
    fixed = convert.restore_powers(text)
    assert "10^9 + 7" in fixed and "2 * 10^5" in fixed and "-2^31 <= x <= 2^31 - 1" in fixed
    assert "<= 100\n" in fixed and fixed.endswith("<= 1000")


def test_questions_with_several_answers_are_skipped():
    text = make_row()["problem_description"].replace("return the sum", "return any valid sum")
    with pytest.raises(convert.Skip, match="several"):
        convert.convert(make_row(problem_description=text))


@pytest.mark.parametrize(
    "line, good, bad",
    [
        ("1 <= m, n <= 5", {"m": 1, "n": 5}, {"m": 1, "n": 6}),
        ("1 <= k <= nums.length", {"k": 2, "nums": [1, 2]}, {"k": 3, "nums": [1, 2]}),
        ("-10^2 <= grid[i][j] <= 10^2", {"grid": [[1], [-100]]}, {"grid": [[1], [-101]]}),
        ("1 <= words[i].length <= 3", {"words": ["abc"]}, {"words": ["ab", ""]}),
        ("nums is sorted in non-decreasing order.", {"nums": [1, 1, 2]}, {"nums": [2, 1]}),
        ("nums is sorted in strictly increasing order.", {"nums": [1, 2]}, {"nums": [1, 1]}),
        ("nums is sorted in non-increasing order.", {"nums": [2, 1, 1]}, {"nums": [1, 2]}),
        ("All the integers in nums are unique.", {"nums": [1, 2]}, {"nums": [1, 1]}),
        ("s consists of lowercase English letters.", {"s": "ab"}, {"s": "aB"}),
    ],
)
def test_constraints(line, good, bad):
    assert constraints.allowed(good, [line])
    assert not constraints.allowed(bad, [line])


def test_constraints_use_derived_names_and_node_counts():
    lines = ["n == grid.length", "0 <= x < n"]
    assert constraints.allowed({"grid": [[1], [2]], "x": 1}, lines)
    assert not constraints.allowed({"grid": [[1], [2]], "x": 2}, lines)
    lines = ["The number of nodes in the tree is in the range [1, 10^1]."]
    assert constraints.allowed({"root": [1, None, 2]}, lines, {"root": "TreeNode"})
    assert not constraints.allowed({"root": []}, lines, {"root": "TreeNode"})


def test_constraints_never_run_code():
    assert constraints.allowed({"x": 1}, ["__import__('os').abort() <= x"])


def test_mutants_change_one_token():
    code = "def f(a, b):\n    return a < b and a + 1 > 0\n"
    found = list(mutate.mutants(code, 10))
    assert len(found) == 6 and all(m != code for m in found)
    assert found == list(mutate.mutants(code, 10))


@pytest.mark.skipif(not verify.sandbox_command(), reason="no sandbox on this computer")
def test_sandbox_checks_questions_and_blocks_files_and_network(tmp_path):
    q = convert.convert(make_row())
    target = tmp_path / "escaped"
    attack = "class Solution:\n    def addUp(self, nums):\n        {}\n        return sum(nums)\n"
    questions = [
        q,
        {**q, "slug": "wrong", "solution": attack.format("return 0")},
        {**q, "slug": "writes", "solution": attack.format(f"open({str(target)!r}, 'w')")},
        {**q, "slug": "network", "solution": attack.format("import socket; socket.create_connection(('127.0.0.1', 9))")},
        {**q, "slug": "crash", "solution": attack.format("import os; os._exit(1)")},
        {**q, "slug": "after"},
    ]
    verdicts = verify.verify(questions, verify.sandbox_command(), tmp_path / "cache.json")
    assert {slug: v["ok"] for slug, v in verdicts.items()} == {
        "add-them-up": True, "wrong": False, "writes": False, "network": False, "crash": False, "after": True,
    }
    assert not target.exists()


def test_company_lists_and_bank(tmp_path):
    import zipfile

    path = tmp_path / "c.zip"
    header = "Difficulty,Title,Frequency,Acceptance Rate,Link,Topics\n"
    row = "EASY,Add Them Up,{},0.5,https://leetcode.com/problems/add-them-up,Array\n"
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("repo/Google/5. All.csv", header + row.format(75))
        z.writestr("repo/Google/2. Three Months.csv", header + row.format(100))
        z.writestr("repo/Notion/5. All.csv", header + row.format(50))
    asked = companies.read_lists(path)
    assert asked["add-them-up"]["companies"]["Google"] == {"frequency": 75.0, "recent": True}
    assert companies.segment("Google") == "Big tech" and companies.segment("Notion") == "Startup"
    assert companies.segment("Scale AI") == "Startup" and companies.segment("Jane Street") == "Finance"

    import sqlite3

    bank = tmp_path / "bank.db"
    import_bank.write_bank(bank, [{**convert.convert(make_row()), "bug": None}], asked)
    with sqlite3.connect(bank) as db:
        assert db.execute("SELECT title, difficulty FROM questions").fetchall() == [("Add Them Up", "Easy")]
        assert db.execute("SELECT COUNT(*) FROM asked").fetchone() == (2,)


def test_approx_compare():
    assert harness.matches([0.1 + 0.2, 1], [0.3, 1.0], {"compare": "approx"}, {})
    assert not harness.matches(0.31, 0.3, {"compare": "approx"}, {})
    assert not harness.matches(None, 0.3, {"compare": "approx"}, {})


def test_leetcode_names_need_no_import_and_builtins_win():
    code = "class Solution:\n    def f(self):\n        return [len(Counter('aab')), inf > 1, pow(2, 5, 7), heapq.heappop([1])]\n"
    r = harness.run_solution(code, {"method": "f"}, [{"input": {}, "expected": [2, True, 4, 1]}])
    assert r["status"] == "Accepted", r


def drill(**changes):
    row = {
        "id": 0, "text": "Write a python function to add up a list.", "code": "def Add(a,n):\r\n  t=0\r\n  for x in a:\r\n    t+=x\r\n  return t",
        "tests": ["assert Add([1,2],2) == 3", "assert Add([],0) == 0", "assert Add([5],1)==5"], "clean": False,
    }
    return drills.convert({**row, **changes})


def test_a_drill_becomes_a_basic_question():
    q = drill()
    assert (q["slug"], q["meta"]["title"], q["meta"]["category"]) == ("mbpp-0", "Add up a list", "For Loops")
    assert q["starter"] == "def Add(a, n):\n    pass\n"
    assert "`n` is the length of `a`." in q["description"]
    assert [t.get("hidden", False) for t in q["tests"]] == [False, False, True]
    assert harness.run_solution(q["solution"], q["meta"], q["tests"])["status"] == "Accepted"


@pytest.mark.parametrize(
    "changes",
    [
        {"text": "Match a string using regex."}, {"code": "import re\ndef Add(a, n): return 1"}, {"id": 443},
        {"tests": ["assert Add((1,2),2) == 3"] * 3}, {"tests": ["assert Add([1],1) == 1"] * 3}, {"code": "def Add(a,n) return"},
    ],
)
def test_unsuitable_drills_are_skipped(changes):
    with pytest.raises(convert.Skip):
        drill(**changes)


def test_drills_dont_hide_pythons_own_names():
    q = drill(code="def Add(list, n):\n  return sum(list)")
    assert q["starter"].startswith("def Add(items, n):")
    assert "sum(items)" in q["solution"] and list(q["tests"][0]["input"]) == ["items", "n"]
