"""Every topic has a reading, and the code in it does what the text says."""

import json
import re
import sys
import traceback
from collections import defaultdict
from pathlib import Path

import pytest

WEB = Path(__file__).resolve().parent.parent / "web"
GUIDES = sorted((WEB / "guides").glob("*.md"))
TOPICS = json.loads((WEB / "guides" / "index.json").read_text())


def test_every_topic_has_a_guide():
    problems = json.loads((WEB / "problems" / "index.json").read_text())
    scenarios = json.loads((WEB / "scenarios" / "index.json").read_text())
    wanted = {p["category"] for p in problems} | {s["kind"] for s in scenarios} | {"Bug hunts"}
    assert wanted <= set(TOPICS)
    assert {f"{name}.md" for name in TOPICS.values()} == {g.name for g in GUIDES}


@pytest.mark.parametrize("guide", GUIDES, ids=lambda g: g.stem)
def test_examples_do_what_the_comments_say(guide):
    text = guide.read_text()
    # Keep the line numbers of the page, so a failure points to the right line.
    code, inside = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            inside = line == "```python"
            line = ""
        code.append(line if inside else "")
    printed = defaultdict(list)

    def show(*values):
        printed[sys._getframe(1).f_lineno].append(" ".join(map(str, values)))

    try:
        exec(compile("\n".join(code), guide.name, "exec"), {"print": show, "__name__": "guide"})
    except Exception:
        pytest.fail(traceback.format_exc())
    for number, line in enumerate(code, 1):
        promised = re.search(r"\bprint\(.*\)\s+# (.+)$", line)
        if promised:
            assert ", ".join(printed[number]) == promised[1].replace(", then ", ", "), f"{guide.name}:{number}"


@pytest.mark.parametrize("guide", GUIDES, ids=lambda g: g.stem)
def test_guides_have_the_same_shape(guide):
    text = guide.read_text()
    assert text.startswith("# ") and text.count("```") % 2 == 0
    assert all(url.startswith("https://") for url in re.findall(r"\]\((.+?)\)", text))
