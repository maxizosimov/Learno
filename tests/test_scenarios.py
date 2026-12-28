import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_scenarios  # noqa: E402,F401  (loads every definition)
import workspace  # noqa: E402
from scenariogen import core  # noqa: E402

VISIBLE = 'from a import f\n\ndef test_f():\n    """f doubles"""\n    eq(f(2), 4)\n'
HIDDEN = 'from a import f\n\ndef test_zero():\n    """f of 0"""\n    eq(f(0), 0)\n'


def run(code, include_hidden=True, **files):
    text = workspace.run_exercise_json(json.dumps({"a.py": code, **files}), json.dumps({"visible": VISIBLE, "hidden": HIDDEN}), include_hidden)
    return json.loads(text)


def test_accepted_and_titles():
    r = run("def f(x):\n    return 2 * x\n")
    assert (r["status"], r["passed"], r["total"]) == ("Accepted", 2, 2)
    assert [c["title"] for c in r["cases"]] == ["f doubles", "f of 0"]


def test_run_leaves_out_hidden_tests():
    assert [c["hidden"] for c in run("def f(x):\n    return 2 * x\n", False)["cases"]] == [False]


def test_wrong_value_is_explained():
    r = run("def f(x):\n    return x\n")
    assert r["status"] == "Tests failed" and r["passed"] == 1
    assert "expected 4" in r["cases"][0]["error"] and "got 2" in r["cases"][0]["error"]


def test_errors_point_at_the_learners_file():
    error = run("def f(x):\n    return x / 0\n")["cases"][0]["error"]
    assert "a.py, line 2, in f" in error and "ZeroDivisionError" in error and "workspace.py" not in error


def test_syntax_errors_and_exit_are_reported():
    assert "SyntaxError" in run("def f(x)\n")["cases"][0]["error"]
    assert "SystemExit" in run("raise SystemExit\n")["cases"][0]["error"]


def test_every_test_starts_fresh():
    r = run("seen = []\ndef f(x):\n    seen.append(x)\n    return 2 * x if len(seen) == 1 else -1\n")
    assert r["status"] == "Accepted"


def test_print_is_captured():
    assert run("def f(x):\n    print('hi')\n    return 2 * x\n")["cases"][0]["stdout"] == "hi\n"


@pytest.mark.parametrize("definition", core.REGISTRY, ids=lambda e: e["slug"])
def test_exercise_is_solvable_and_up_to_date(definition):
    """The solution passes, the start fails, every planted bug is caught, and web/ has the latest version."""
    meta, body = core.build_one(definition)
    saved = json.loads((core.OUT / f"{meta['slug']}.json").read_text(encoding="utf-8"))
    assert saved == json.loads(json.dumps({**meta, **body}))


def test_there_is_enough_to_clear_each_kind():
    index = json.loads((core.OUT / "index.json").read_text(encoding="utf-8"))
    assert len(index) == len(core.REGISTRY) == 40
    for kind in core.KINDS:
        for level in ("Easy", "Medium"):
            assert sum(e["kind"] == kind and e["difficulty"] == level for e in index) >= 3
