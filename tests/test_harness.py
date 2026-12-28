import json
from pathlib import Path
from types import SimpleNamespace

import harness
import pytest

FIXTURES = Path(__file__).with_name("fixtures")
PROBLEMS = Path(__file__).resolve().parent.parent / "web" / "problems"
PROBLEM_SLUGS = sorted(p.name for p in PROBLEMS.iterdir() if p.is_dir())


def load_problem(slug, root=FIXTURES):
    def read(name):
        return (root / slug / name).read_text(encoding="utf-8")

    return SimpleNamespace(
        meta=json.loads(read("meta.json")),
        tests=json.loads(read("tests.json")),
        starter=read("starter.py"),
        description=read("description.md"),
    )


@pytest.fixture
def add():
    return load_problem("add")


def run(code, problem, include_hidden=True):
    # Go through run_json, as worker.js does. Reject NaN and Infinity like JavaScript's JSON.parse.
    def reject(name):
        raise ValueError(f"{name} is not valid JSON")

    text = harness.run_json(code, json.dumps(problem.meta), json.dumps(problem.tests), include_hidden)
    return json.loads(text, parse_constant=reject)


def test_accepted(add):
    r = run("class Solution:\n    def add(self, a, b):\n        return a + b\n", add)
    assert r["status"] == "Accepted"
    assert (r["passed"], r["total"]) == (2, 2)
    assert r["runtime_ms"] >= 0


def test_run_skips_hidden_tests(add):
    r = run(add.starter, add, include_hidden=False)
    assert r["total"] == 1
    assert not r["cases"][0]["hidden"]


def test_wrong_answer(add):
    r = run("class Solution:\n    def add(self, a, b):\n        return a - b\n", add)
    assert r["status"] == "Wrong Answer"
    assert r["cases"][0]["output"] == -1


def test_syntax_error_is_compile_error(add):
    r = run("class Solution:\n    def add(self, a, b)\n        return a\n", add)
    assert r["status"] == "Compile Error"
    assert "SyntaxError" in r["message"]


def test_missing_solution_class(add):
    r = run("def add(a, b):\n    return a + b\n", add)
    assert r["status"] == "Compile Error"
    assert "Solution" in r["message"]


def test_runtime_error_shows_user_line(add):
    r = run("class Solution:\n    def add(self, a, b):\n        return a / 0\n", add)
    assert r["status"] == "Runtime Error"
    err = r["cases"][0]["error"]
    assert "ZeroDivisionError" in err and "Line 3" in err
    assert "harness" not in err


def test_print_is_captured_not_breaking_results(add):
    r = run("class Solution:\n    def add(self, a, b):\n        print('debug', a)\n        return a + b\n", add)
    assert r["status"] == "Accepted"
    assert r["cases"][0]["stdout"] == "debug 1\n"


def test_typing_names_available_without_import(add):
    code = "class Solution:\n    def add(self, a: int, b: int) -> Optional[List[int]]:\n        return a + b\n"
    assert run(code, add)["status"] == "Accepted"


def test_linked_list_conversion():
    p = load_problem("echo_list")
    code = (
        "class Solution:\n"
        "    def echo(self, head):\n"
        "        assert head is None or isinstance(head, ListNode)\n"
        "        return head\n"
    )
    assert run(code, p)["status"] == "Accepted"


def test_linked_list_cycle_is_reported():
    p = load_problem("echo_list")
    code = "class Solution:\n    def echo(self, head):\n        if head: head.next = head\n        return head\n"
    r = run(code, p)
    assert r["status"] == "Runtime Error"
    assert "cycle" in r["cases"][0]["error"]


def test_index_lists_every_problem():
    index = json.loads((PROBLEMS / "index.json").read_text(encoding="utf-8"))
    assert sorted(e["slug"] for e in index) == PROBLEM_SLUGS


@pytest.mark.parametrize("slug", PROBLEM_SLUGS)
def test_real_problems_load_and_starters_compile(slug):
    p = load_problem(slug, PROBLEMS)
    assert p.meta["title"] and p.meta["difficulty"] in {"Basic", "Easy", "Medium", "Hard"}
    assert p.description
    # Starter code returns None, so it should run (and fail) rather than crash.
    r = run(p.starter, p, include_hidden=False)
    assert r["total"] > 0
    assert r["status"] == "Wrong Answer"


def test_non_ascii_code_and_output(add):
    code = "# café ✓ 日本\nclass Solution:\n    def add(self, a, b):\n        print('→ µs')\n        return a + b\n"
    r = run(code, add)
    assert r["status"] == "Accepted"
    assert r["cases"][0]["stdout"] == "→ µs\n"


def test_unordered_compare(add):
    add.meta["compare"] = "unordered"
    add.tests = [{"input": {"a": 1, "b": 2}, "expected": [1, 2]}]
    assert run("class Solution:\n    def add(self, a, b):\n        return [b, a]\n", add)["status"] == "Accepted"


def test_infinity_stays_valid_json(add):
    r = run("class Solution:\n    def add(self, a, b):\n        return float('inf')\n", add)
    assert r["status"] == "Wrong Answer"
    assert r["cases"][0]["output"] == "inf"


def test_exit_is_reported(add):
    r = run("class Solution:\n    def add(self, a, b):\n        raise SystemExit\n", add)
    assert r["status"] == "Runtime Error"
    assert "SystemExit" in r["cases"][0]["error"]


def test_changing_the_input_does_not_change_what_is_shown():
    p = load_problem("echo_list")
    p.meta = {"method": "echo"}
    r = run("class Solution:\n    def echo(self, head):\n        head.clear()\n        return head\n", p)
    assert r["cases"][0]["input"] == {"head": [1, 2, 3]}


def test_dataclass_in_solution(add):
    code = (
        "from __future__ import annotations\n"
        "from dataclasses import dataclass\n"
        "@dataclass\n"
        "class Pair:\n"
        "    a: int\n"
        "    b: int\n"
        "class Solution:\n"
        "    def add(self, a, b):\n"
        "        p = Pair(a, b)\n"
        "        return p.a + p.b\n"
    )
    assert run(code, add)["status"] == "Accepted"


def test_runaway_recursion_keeps_the_error_visible(add):
    r = run("class Solution:\n    def add(self, a, b):\n        return self.add(a, b)\n", add)
    err = r["cases"][0]["error"]
    assert r["status"] == "Runtime Error"
    assert "RecursionError" in err and "earlier calls not shown" in err
    assert len(err) < 800
