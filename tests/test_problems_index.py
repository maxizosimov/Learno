"""The list the app shows, and the order it puts questions in."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from effort import effort  # noqa: E402
from problemgen import core  # noqa: E402

INDEX = json.loads((ROOT / "web" / "problems" / "index.json").read_text(encoding="utf-8"))


def test_index_matches_the_folders():
    folders = {d.name for d in (ROOT / "web" / "problems").iterdir() if d.is_dir()}
    assert {e["slug"] for e in INDEX} == folders
    for entry in INDEX:
        meta = json.loads((ROOT / "web" / "problems" / entry["slug"] / "meta.json").read_text(encoding="utf-8"))
        assert all(entry[k] == meta[k] for k in ("title", "difficulty", "category", "tags")), entry["slug"]


def test_the_app_and_the_builder_agree_on_topics():
    stages = (ROOT / "web" / "problems.js").read_text(encoding="utf-8").split("export const CATEGORIES")[0]
    topics = [t for block in re.findall(r"topics: \[(.*?)\]", stages, re.S) for t in re.findall(r'"(.+?)"', block)]
    assert sorted(topics) == sorted(core.CATEGORIES + core.BASICS)


def test_basics_have_enough_steps():
    for topic in core.BASICS:
        steps = [e for e in INDEX if e["category"] == topic]
        assert len(steps) >= 8 and all(e["difficulty"] == "Basic" for e in steps), topic


def test_effort_grows_with_loops_recursion_and_helpers():
    flat = "def f(a):\n    for x in a:\n        print(x)\n    for y in a:\n        print(y)\n"
    nested = "def f(a):\n    for x in a:\n        print(x)\n        for y in a:\n            print(y)\n"
    assert effort("def f(a):\n    return a\n") < effort(flat) < effort(nested)
    assert effort("def f(a):\n    return f(a)\n") > effort("def f(a):\n    return g(a)\n")
    assert effort("import re\ndef f(a: int) -> int:\n    return a\n") == effort("def f(a):\n    return a\n")
