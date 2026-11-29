"""Loads problems from the problems/ folder.

Each problem is a folder:
  problems/<slug>/
    meta.json        title, difficulty, tags, method, arg_types, return_type, compare
    description.md   the problem statement
    starter.py       starter code shown in the editor
    tests.json       list of {"input": {...}, "expected": ..., "hidden": bool}
"""

import json
from dataclasses import dataclass, field
from pathlib import Path

PROBLEMS_DIR = Path(__file__).resolve().parent.parent / "problems"

DIFFICULTY_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}


@dataclass
class Problem:
    slug: str
    title: str
    difficulty: str
    method: str
    description: str
    starter_code: str
    tests: list[dict]
    tags: list[str] = field(default_factory=list)
    arg_types: dict[str, str] = field(default_factory=dict)
    return_type: str | None = None
    compare: str = "exact"  # "exact" or "unordered"

    @property
    def examples(self) -> list[dict]:
        return [t for t in self.tests if not t.get("hidden")]

    def summary(self) -> dict:
        return {"slug": self.slug, "title": self.title, "difficulty": self.difficulty, "tags": self.tags}


def load_problem(slug: str, root: Path = PROBLEMS_DIR) -> Problem:
    folder = root / slug
    if not (folder / "meta.json").is_file():
        raise KeyError(slug)
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    return Problem(
        slug=slug,
        description=(folder / "description.md").read_text(encoding="utf-8"),
        starter_code=(folder / "starter.py").read_text(encoding="utf-8"),
        tests=json.loads((folder / "tests.json").read_text(encoding="utf-8")),
        **meta,
    )


def list_problems(root: Path = PROBLEMS_DIR) -> list[Problem]:
    problems = [load_problem(p.name, root) for p in root.iterdir() if (p / "meta.json").is_file()]
    return sorted(problems, key=lambda p: (DIFFICULTY_ORDER.get(p.difficulty, 9), p.title))
