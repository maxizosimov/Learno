from pathlib import Path

import pytest

from learno.problems import list_problems, load_problem
from learno.runner import run_solution

FIXTURES = Path(__file__).with_name("fixtures")


@pytest.fixture
def add():
    return load_problem("add", FIXTURES)


def run(code, problem, cases=None, **kw):
    return run_solution(code, problem, problem.tests if cases is None else cases, **kw)


def test_accepted(add):
    r = run("class Solution:\n    def add(self, a, b):\n        return a + b\n", add)
    assert r["status"] == "Accepted"
    assert (r["passed"], r["total"]) == (2, 2)
    assert r["runtime_ms"] >= 0


def test_examples_exclude_hidden(add):
    assert len(add.examples) == 1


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


def test_timeout(add):
    r = run("class Solution:\n    def add(self, a, b):\n        while True: pass\n", add, timeout=1)
    assert r["status"] == "Time Limit Exceeded"


def test_print_is_captured_not_breaking_results(add):
    r = run("class Solution:\n    def add(self, a, b):\n        print('debug', a)\n        return a + b\n", add)
    assert r["status"] == "Accepted"
    assert r["cases"][0]["stdout"] == "debug 1\n"


def test_typing_names_available_without_import(add):
    code = "class Solution:\n    def add(self, a: int, b: int) -> Optional[List[int]]:\n        return a + b\n"
    assert run(code, add)["status"] == "Accepted"


def test_linked_list_conversion():
    p = load_problem("echo_list", FIXTURES)
    code = (
        "class Solution:\n"
        "    def echo(self, head):\n"
        "        assert head is None or isinstance(head, ListNode)\n"
        "        return head\n"
    )
    assert run(code, p)["status"] == "Accepted"


def test_linked_list_cycle_is_reported():
    p = load_problem("echo_list", FIXTURES)
    code = "class Solution:\n    def echo(self, head):\n        if head: head.next = head\n        return head\n"
    r = run(code, p)
    assert r["status"] == "Runtime Error"
    assert "cycle" in r["cases"][0]["error"]


def test_real_problems_load_and_starters_compile():
    problems = list_problems()
    assert {p.slug for p in problems} >= {"two_sum", "valid_parentheses", "reverse_linked_list"}
    for p in problems:
        assert p.examples, p.slug
        # Starter code returns None, so it should run (and fail) rather than crash.
        assert run(p.starter_code, p, p.examples)["status"] == "Wrong Answer", p.slug


def test_non_ascii_code_and_output(add):
    # Windows defaults to a non-UTF-8 code page; make sure unicode survives the round trip.
    code = "# café ✓ 日本\nclass Solution:\n    def add(self, a, b):\n        print('→ µs')\n        return a + b\n"
    r = run(code, add)
    assert r["status"] == "Accepted"
    assert r["cases"][0]["stdout"] == "→ µs\n"
