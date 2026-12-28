"""Builds real-world exercises from short definitions.

A definition holds the finished, working files. What the learner starts from is made by
putting bugs in (`bugs`) or by swapping in unfinished files (`starter`). The build checks
that the finished files pass, that the starting files fail a visible test, and that the
tests catch every bug on its own.
"""

import json
import sys
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "web"))
import workspace  # noqa: E402

OUT = ROOT / "web" / "scenarios"
KINDS = ("Debugging", "Extending code", "Building", "System design")
REGISTRY = []


def clean(text):
    return dedent(text).strip() + "\n"


def exercise(slug, title, kind, difficulty, minutes, style, tags, brief, files=None, visible="", hidden="", bugs=(), starter=None, checklist=()):
    assert kind in KINDS and difficulty in ("Easy", "Medium", "Hard"), slug
    REGISTRY.append(
        dict(
            slug=slug, title=title, kind=kind, difficulty=difficulty, minutes=minutes, style=style, tags=tags, brief=clean(brief),
            files={name: clean(text) for name, text in (files or {}).items()},
            visible=clean(visible), hidden=clean(hidden), bugs=list(bugs),
            starter={name: clean(text) for name, text in (starter or {}).items()}, checklist=list(checklist),
        )
    )


def with_bugs(files, bugs):
    files = dict(files)
    for name, good, bad in bugs:
        assert files[name].count(good) == 1, f"{name}: {good!r} appears {files[name].count(good)} times"
        files[name] = files[name].replace(good, bad)
    return files


def build_one(e):
    meta = {k: e[k] for k in ("slug", "title", "kind", "difficulty", "minutes", "style", "tags")}
    if e["kind"] == "System design":
        assert len(e["checklist"]) >= 6, e["slug"]
        return meta, {"brief": e["brief"], "files": {"answer.md": e["starter"]["answer.md"]}, "checklist": e["checklist"]}

    start = {**with_bugs(e["files"], e["bugs"]), **e["starter"]}
    assert start.keys() == e["files"].keys(), f"{e['slug']}: starter has a file the solution doesn't"
    run = lambda files, secret=True: workspace.run_exercise(files, e["visible"], e["hidden"], secret)
    solved = run(e["files"])
    assert solved["status"] == "Accepted", (e["slug"], [c for c in solved["cases"] if not c["passed"]])
    assert run(start, False)["status"] != "Accepted", f"{e['slug']}: nothing visible fails at the start"
    for bug in e["bugs"]:
        assert run(with_bugs(e["files"], [bug]))["status"] != "Accepted", f"{e['slug']}: tests miss {bug}"
    return meta, {"brief": e["brief"], "files": start, "tests": {"visible": e["visible"], "hidden": e["hidden"]}}


def build_all(out=OUT):
    slugs = [e["slug"] for e in REGISTRY]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    built = [build_one(e) for e in REGISTRY]
    out.mkdir(parents=True, exist_ok=True)
    dump = lambda value: json.dumps(value, ensure_ascii=False, indent=1) + "\n"
    for meta, body in built:
        (out / f"{meta['slug']}.json").write_text(dump({**meta, **body}), encoding="utf-8")
    (out / "index.json").write_text(dump([meta for meta, _ in built]), encoding="utf-8")
    return [meta for meta, _ in built]
