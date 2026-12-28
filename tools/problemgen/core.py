"""Builds problem folders from short definitions.

Each problem has a reference solution. Expected outputs are computed by running it
through the same harness the app uses, so the tests can't disagree with the runner.
The build also checks that the reference is Accepted and the starter code is not.
"""

import ast
import json
import random
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "web"))
import harness  # noqa: E402

from effort import effort  # noqa: E402

OUT = ROOT / "web" / "problems"
# Topics made of small steps in a fixed order, with a lesson. The others are interview topics.
BASICS = [
    "Numbers & Variables",
    "If Statements",
    "For Loops",
    "While Loops",
    "Strings",
    "Lists",
    "Nested Loops",
    "Dictionaries & Sets",
    "Putting It Together",
    "Classes",
    "Recursion",
]
CATEGORIES = [
    "Arrays & Hashing",
    "Two Pointers",
    "Sliding Window",
    "Stack",
    "Binary Search",
    "Linked List",
    "Trees",
    "Tries",
    "Heap",
    "Backtracking",
    "Graphs",
    "1-D Dynamic Programming",
    "2-D Dynamic Programming",
    "Greedy",
    "Intervals",
    "Math & Geometry",
    "Bit Manipulation",
]
LESSONS = {}
# Problems written by hand in web/problems/. Their solutions are only used to put them in order.
HANDMADE = {
    "two_sum": """
class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i, n in enumerate(nums):
            if target - n in seen:
                return [seen[target - n], i]
            seen[n] = i
""",
    "valid_parentheses": """
class Solution:
    def isValid(self, s):
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for c in s:
            if c in pairs:
                if not stack or stack.pop() != pairs[c]:
                    return False
            else:
                stack.append(c)
        return not stack
""",
    "reverse_linked_list": """
class Solution:
    def reverseList(self, head):
        prev = None
        while head:
            head.next, prev, head = prev, head, head.next
        return prev
""",
}
REGISTRY = []

LIST_NOTE = """Lists are shown as arrays, but your function works with `ListNode` objects:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```"""

TREE_NOTE = """Trees are shown as level-order arrays, where `null` marks a missing child. Your function works with `TreeNode` objects:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```"""

LIST_STARTER = """# Definition for singly-linked list (already provided, no import needed):
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
"""

TREE_STARTER = """# Definition for a binary tree node (already provided, no import needed):
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
"""


def rng(seed):
    return random.Random(seed)


def dedent_starter(text):
    """Dedent the code but keep the unindented comment header (LIST_STARTER, TREE_STARTER)."""
    lines = text.split("\n")
    i = 0
    while i < len(lines) and lines[i].startswith("#"):
        i += 1
    header = "\n".join(lines[:i])
    body = textwrap.dedent("\n".join(lines[i:])).strip()
    return (header + "\n" if header else "") + body + "\n"


def problem(
    slug,
    title,
    difficulty,
    category,
    tags,
    starter,
    statement,
    solution,
    examples,
    hidden=(),
    constraints=(),
    followup=None,
    **meta,
):
    assert category in CATEGORIES + BASICS, category
    REGISTRY.append(
        dict(
            slug=slug,
            title=title,
            difficulty=difficulty,
            category=category,
            tags=tags,
            starter=dedent_starter(starter),
            statement=textwrap.dedent(statement).strip(),
            solution=textwrap.dedent(solution).strip() + "\n",
            examples=list(examples),
            hidden=list(hidden),
            constraints=list(constraints),
            followup=followup,
            meta=meta,
        )
    )


def lesson(topic, text):
    assert topic in BASICS, topic
    LESSONS[topic] = text.strip()


def blank_out(solution, keep):
    """The code to start from: every function and class without its body, except the class `keep` doesn't name."""
    tree = ast.parse(solution)
    lines = solution.splitlines()
    out = []
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name != keep:
            out.append("\n".join(lines[node.lineno - 1 : node.end_lineno]))
        elif isinstance(node, ast.ClassDef):
            methods = [f"{lines[m.lineno - 1]}\n        pass" for m in node.body]
            out.append(lines[node.lineno - 1] + "\n" + "\n\n".join(methods))
        else:
            out.append(f"{lines[node.lineno - 1]}\n    pass")
    return "\n\n\n".join(out) + "\n"


def basic(slug, title, topic, statement, solution, examples, hidden, **meta):
    """A small step in one of the BASICS. Tests are argument tuples, or for a class what ops() makes."""
    solution = solution.strip() + "\n"
    main = ast.parse(solution).body[-1]
    if isinstance(main, ast.ClassDef):
        meta = {"kind": "design", "class": main.name, **meta}
        cases = lambda tests: list(tests)
    else:
        meta = {"function": main.name, **meta}
        names = [a.arg for a in main.args.args]
        cases = lambda tests: [dict(zip(names, args, strict=True)) for args in tests]
    problem(slug, title, "Basic", topic, [], "", statement, solution, cases(examples), cases(hidden), **meta)
    REGISTRY[-1]["starter"] = blank_out(solution, main.name)


def fmt(value):
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False)


def example_block(n, case, meta, explanation=None):
    kind = meta.get("kind", "method")
    if kind == "design":
        text = f"Input:\n{fmt(case['input']['operations'])}\n{fmt(case['input']['arguments'])}\nOutput:\n{fmt(case['expected'])}"
    else:
        args = ", ".join(f"{k} = {fmt(v)}" for k, v in case["input"].items())
        text = f"Input: {args}\nOutput: {fmt(case['expected'])}"
    return f"**Example {n}**\n```\n{text}\n```"


def build_one(p):
    meta = {"title": p["title"], "difficulty": p["difficulty"], "category": p["category"], "tags": p["tags"]}
    meta.update(p["meta"])
    if meta.get("kind", "method") == "method":
        assert "method" in meta or "function" in meta, p["slug"]
    target = harness.load_target(p["solution"], meta)

    tests = []
    for inputs, hidden in [(p["examples"], False), (p["hidden"], True)]:
        for inp in inputs:
            case = {"input": inp, "expected": None}
            entry = harness.run_case(target, case, meta, p["solution"])
            if "error" in entry:
                raise RuntimeError(f"{p['slug']}: reference failed on {fmt(inp)[:200]}\n{entry['error']}")
            test = {"input": inp, "expected": entry["output"]}
            if hidden:
                test["hidden"] = True
            tests.append(test)

    ref = harness.run_solution(p["solution"], meta, tests)
    assert ref["status"] == "Accepted", (p["slug"], ref["status"], ref["cases"][:1])
    start = harness.run_solution(p["starter"], meta, tests, include_hidden=False)
    assert start["status"] == "Wrong Answer", (p["slug"], start["status"], start.get("message"))
    if p["category"] in BASICS:
        assert len(tests) >= 5 and len({fmt(t["expected"]) for t in tests}) > 1, p["slug"]

    types_used = set(meta.get("arg_types", {}).values()) | {meta.get("return_type")}
    parts = [p["statement"]]
    if types_used & {"ListNode", "ListNode[]"}:
        parts.append(LIST_NOTE)
    if types_used & {"TreeNode", "TreeNode.val"}:
        parts.append(TREE_NOTE)
    if meta.get("compare") == "checker":
        parts.append("Any valid answer is accepted.")
    elif meta.get("compare") in ("unordered", "unordered_nested"):
        parts.append("You may return the answer in any order.")
    parts += [example_block(i + 1, t, meta) for i, t in enumerate(t for t in tests if not t.get("hidden"))]
    if p["constraints"]:
        parts.append("**Constraints**\n" + "\n".join(f"- {c}" for c in p["constraints"]))
    if p["followup"]:
        parts.append(f"**Follow-up:** {p['followup']}")

    if p["category"] in BASICS:
        # Open for the first few of a topic, then one click away.
        first = [q["slug"] for q in REGISTRY if q["category"] == p["category"]].index(p["slug"]) < 3
        parts.append(f"<details{' open' if first else ''}>\n<summary>Reminder: {p['category'].lower()}</summary>\n\n{LESSONS[p['category']]}\n\n</details>")

    folder = OUT / p["slug"]
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "meta.json").write_text(json.dumps(meta, ensure_ascii=False) + "\n", encoding="utf-8")
    (folder / "description.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    (folder / "starter.py").write_text(p["starter"], encoding="utf-8")
    (folder / "tests.json").write_text(json.dumps(tests, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(tests)


def build_all(only=None):
    slugs = [p["slug"] for p in REGISTRY]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    for p in REGISTRY:
        if only and p["slug"] not in only:
            continue
        n = build_one(p)
        print(f"{p['slug']}: {n} tests")
    # What the lists need, so the app doesn't have to open every folder. `order` sorts a topic from easy to hard.
    position = {p["slug"]: i for i, p in enumerate(REGISTRY)}
    solutions = {p["slug"]: p["solution"] for p in REGISTRY} | HANDMADE
    index = []
    for folder in OUT.iterdir():
        if folder.is_dir():
            meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
            order = position[folder.name] if meta["category"] in BASICS else effort(solutions[folder.name])
            index.append({"slug": folder.name} | {k: meta[k] for k in ("title", "difficulty", "category", "tags")} | {"order": order})
    index.sort(key=lambda e: e["slug"])
    (OUT / "index.json").write_text("[\n" + ",\n".join(json.dumps(e, ensure_ascii=False) for e in index) + "\n]\n", encoding="utf-8")
