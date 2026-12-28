"""Turns one row of the question set into the app's problem format."""

import ast
import json
import random
import re

from . import constraints

VISIBLE = 3
HIDDEN = 40
MIN_TESTS = 5
MAX_BYTES = 150_000
MANY_ANSWERS = re.compile(
    r"return any\b|any of them|any valid|any (?:one )?of (?:the|those) (?:answers|solutions)|any (?:such|possible) (?:answer|array|string)"
    r"|accept(?:s|ed)? any|any answer|any solution",
    re.I,
)
NODE_CALLS = {"list_node": "ListNode", "tree_node": "TreeNode"}


class Skip(Exception):
    """The question can't be used; the message says why."""


def literal(node):
    """A test value and the node type it stands for, if any."""
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in NODE_CALLS:
        return ast.literal_eval(node.args[0]) or [], NODE_CALLS[node.func.id]
    if isinstance(node, ast.List) and any(isinstance(x, ast.Call) for x in node.elts):
        items = [literal(x) for x in node.elts]
        if any(kind not in (None, "ListNode") for _, kind in items):
            raise ValueError("unsupported list")
        return [v for v, _ in items], "ListNode[]"
    return ast.literal_eval(node), None


def read_case(node):
    """(input, expected, arg types, return type) from one `assert` in the row's tests."""
    test = node.test
    if isinstance(test, ast.Compare):
        call, expected = test.left, test.comparators[0]
    else:  # is_same_list(candidate(...), list_node([...]))
        call, expected = test.args
    case, arg_types = {}, {}
    for keyword in call.keywords:
        case[keyword.arg], kind = literal(keyword.value)
        if kind:
            arg_types[keyword.arg] = kind
    if call.args:
        raise ValueError("unnamed arguments")
    expected, return_type = literal(expected)
    json.dumps([case, expected], allow_nan=False)
    return case, expected, arg_types, return_type


def signature(starter):
    """Method name, {argument: annotation} and return annotation."""
    tree = ast.parse(starter.rstrip() + "\n        pass\n")
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "Solution")
    methods = [n for n in cls.body if isinstance(n, ast.FunctionDef)]
    if len(methods) != 1:
        raise Skip("more than one method")
    method = methods[0]
    args = {a.arg: ast.unparse(a.annotation) if a.annotation else "" for a in method.args.args[1:]}
    return method.name, args, ast.unparse(method.returns) if method.returns else ""


def topic(tags, title, args):
    tags = set(tags)
    kinds = list(args.values())
    has = lambda *names: bool(tags & set(names))
    two_d = has("Matrix") or sum(k in ("str", "List[int]", "List[str]") for k in kinds) >= 2 or "List[List[int]]" in kinds
    if has("Trie"):
        return "Tries"
    if has("Linked List"):
        return "Linked List"
    if has("Binary Tree", "Binary Search Tree"):
        return "Trees"
    if has("Line Sweep") or "interval" in title.lower():
        return "Intervals"
    if has("Backtracking"):
        return "Backtracking"
    if has("Dynamic Programming"):
        return "2-D Dynamic Programming" if two_d else "1-D Dynamic Programming"
    if has("Graph", "Union Find", "Topological Sort", "Shortest Path", "Breadth-First Search", "Depth-First Search", "Tree"):
        return "Graphs"
    if has("Heap (Priority Queue)"):
        return "Heap"
    if has("Sliding Window"):
        return "Sliding Window"
    if has("Stack", "Monotonic Stack"):
        return "Stack"
    if has("Binary Search"):
        return "Binary Search"
    if has("Two Pointers"):
        return "Two Pointers"
    if has("Bit Manipulation", "Bitmask"):
        return "Bit Manipulation"
    if has("Greedy"):
        return "Greedy"
    if has("Math", "Geometry", "Matrix", "Number Theory", "Combinatorics", "Game Theory"):
        return "Math & Geometry"
    return "Arrays & Hashing"


def squash(value):
    return re.sub(r"\s+", "", value if isinstance(value, str) else json.dumps(value))


def shown_inputs(description):
    return [squash(line) for line in re.findall(r"^\s*Input:?(.*)$", description, re.M)]


def choose(cases, description):
    """The question's own examples as visible tests, then a spread of small to large hidden ones."""
    examples = shown_inputs(description)
    text = lambda case: squash(", ".join(f"{k}={json.dumps(v)}" for k, v in case["input"].items()))
    visible = [c for e in examples for c in cases if text(c) == e][:VISIBLE]
    size = lambda case: len(json.dumps(case["input"]))
    rest = sorted((c for c in cases if c not in visible), key=size)
    if not visible:
        visible, rest = rest[:VISIBLE], rest[VISIBLE:]
    if len(rest) > HIDDEN:
        step = (len(rest) - 1) / (HIDDEN - 1)
        rest = [rest[round(i * step)] for i in range(HIDDEN)]
    used = sum(map(size, visible))
    hidden = []
    for case in rest:
        used += size(case)
        if used > MAX_BYTES:
            break
        hidden.append({**case, "hidden": True})
    random.Random(len(cases)).shuffle(hidden)
    return visible + hidden


def markdown(description):
    text = description.replace("\xa0", " ").replace("\r", "").replace("\t", "    ")
    body, found, limits = text.rpartition("Constraints:")
    if not found:
        body, limits = text, ""
    intro, *examples = re.split(r"^\s*(Example ?\d*):\s*$", body, flags=re.M)
    out = [paragraphs(intro)]
    for name, content in zip(examples[::2], examples[1::2]):
        content = re.sub(r"\n\s*\n+", "\n", content.strip()).replace("```", "'''")
        out.append(f"**{name}**\n```\n{content}\n```")
    limits, follow, more = re.sub(r"\n\s*\n+", "\n", limits.strip()).partition("Follow up:")
    if limits.strip():
        out.append("**Constraints**\n" + "\n".join(f"- `{x.strip()}`" for x in limits.splitlines() if x.strip()))
    if follow:
        out.append(f"**Follow-up:** {more.strip()}")
    return "\n\n".join(p for p in out if p) + "\n"


def paragraphs(text):
    """Plain text as Markdown. Blocks with aligned spacing are drawings, so they stay as they are."""
    blocks = [b.strip("\n") for b in re.split(r"\n[ \t]*\n+", text) if b.strip()]
    out = []
    for block in blocks:
        if re.search(r"\S {3,}\S|^ {2,}\S", block, re.M) and "```" not in block:
            out.append(f"```\n{block}\n```")
        else:
            out.append(re.sub(r"([\\*_<>`#])", r"\\\1", block).replace("\n", "  \n"))
    return "\n\n".join(out)


def restore_powers(text):
    """The question set lost its superscripts: 10^5 became 105 and 2^31 became 231."""
    body, found, limits = text.rpartition("Constraints:")
    if not found:
        body, limits = text, ""
    limits = re.sub(r"(?<![\w.])10([3-9]|1[0-8])(?![\w.]\w|\w)", r"10^\1", limits)
    limits = re.sub(r"(?<![\w.])2(31|32|63)(?=\b)", r"2^\1", limits)
    body = re.sub(r"\b109 \+ 7\b", "10^9 + 7", body)
    body = re.sub(r"\b10-(\d)\b", r"10^-\1", body)
    body = re.sub(r"(?<![\w.])2(31|63)(?= - 1\b|,|\])", r"2^\1", body)
    return body + found + limits


def convert(row):
    """The question as a dict, still including its reference solution. Raises Skip if it can't be used."""
    description = restore_powers(row["problem_description"])
    if MANY_ANSWERS.search(description):
        raise Skip("several valid answers")
    method, args, returns = signature(row["starter_code"])
    if returns == "None":
        raise Skip("changes its input in place")
    tags = row["tags"] if isinstance(row["tags"], list) else ast.literal_eval(row["tags"])
    title = " ".join(w if w.isupper() else w.capitalize() for w in row["task_id"].split("-"))

    lines = constraints.constraint_lines(description)
    cases, arg_types, return_type = [], {}, None
    for node in ast.parse(row["test"]).body[0].body:
        try:
            case, expected, kinds, kind = read_case(node)
        except (ValueError, TypeError, AttributeError, OverflowError, RecursionError):
            continue
        if expected is None and "Optional" not in returns:
            continue  # the input breaks the question's promise that there is an answer
        arg_types.update(kinds)
        return_type = return_type or kind
        cases.append({"input": case, "expected": expected})
    for name, annotation in args.items():
        if "Node" in annotation and name not in arg_types and "List[" not in annotation:
            arg_types[name] = "TreeNode" if "TreeNode" in annotation else "ListNode"
    if "Node" in returns and not return_type:
        return_type = "TreeNode" if "TreeNode" in returns else "ListNode"
    cases = [c for c in cases if c["input"].keys() == args.keys()]
    for case in cases:
        for name in arg_types:
            if case["input"][name] is None:
                case["input"][name] = []
        if return_type and case["expected"] is None:
            case["expected"] = []
    cases = [c for c in cases if constraints.allowed(c["input"], lines, arg_types)]
    unique = {json.dumps(c["input"], sort_keys=True): c for c in cases}
    tests = choose(list(unique.values()), description)
    if len(tests) < MIN_TESTS:
        raise Skip("too few usable tests")

    meta = {"title": title, "difficulty": row["difficulty"], "category": topic(tags, title, args), "tags": tags, "method": method}
    if arg_types:
        meta["arg_types"] = arg_types
    if return_type:
        meta["return_type"] = return_type
    if "any order" in description.lower() and returns.startswith("List["):
        meta["compare"] = "unordered_nested" if returns.startswith("List[List[") else "unordered"
    elif "float" in returns:
        meta["compare"] = "approx"
    return {
        "slug": row["task_id"],
        "meta": meta,
        "description": markdown(description),
        "starter": row["starter_code"].rstrip() + "\n        pass\n",
        "tests": tests,
        "solution": row["completion"].strip() + "\n",
    }
