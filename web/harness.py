"""Runs a user's solution against test cases and returns a verdict.

In the app this file is loaded by worker.js and runs inside Pyodide (Python in
the browser). It only uses the standard library, so the tests run it in normal
Python too. It doesn't enforce the time limit: runner.js does, by killing the worker.

Problem kinds (meta.json "kind"):
- "method" (default): call Solution().<method>(**input) and compare the result.
- "design": the input is {"operations": [...], "arguments": [[...], ...]}. The first
  operation constructs meta["class"]; the output is every call's result, like LeetCode.
- "roundtrip": call meta["methods"][1](meta["methods"][0](value)) on a meta["class"]
  instance and expect the single input value back (encode/decode, serialize/deserialize).
"""

import builtins
import contextlib
import copy
import importlib
import io
import json
import math
import sys
import time
import traceback
import types
import typing
from collections import deque

FILENAME = "solution.py"
MAX_FRAMES = 6
MAX_NODES = 100_000
MAX_STDOUT = 2_000


# ---- data structures given to solutions ----
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


class Node:
    """Graph node, for Clone Graph."""

    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

    def __repr__(self):
        return f"Node({self.val})"


GIVEN = {"ListNode": ListNode, "TreeNode": TreeNode, "Node": Node}


def to_list_node(values):
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def from_list_node(node):
    out = []
    while node is not None:
        if len(out) >= MAX_NODES:
            raise ValueError("linked list too long - did you create a cycle?")
        out.append(node.val)
        node = node.next
    return out


def to_tree(values):
    """Level-order list (None for a missing child) to a tree."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def from_tree(root):
    out = []
    queue = deque([root])
    count = 0
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        count += 1
        if count > MAX_NODES:
            raise ValueError("tree too large - did you create a cycle?")
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def to_graph(adjacency):
    """Adjacency list, where node i+1's neighbors are adjacency[i], to node 1."""
    if not adjacency:
        return None
    nodes = [Node(i + 1) for i in range(len(adjacency))]
    for node, neighbors in zip(nodes, adjacency):
        node.neighbors = [nodes[j - 1] for j in neighbors]
    return nodes[0]


def graph_nodes(start):
    seen = {}
    queue = deque([start] if start is not None else [])
    while queue:
        node = queue.popleft()
        if id(node) in seen:
            continue
        seen[id(node)] = node
        if len(seen) > MAX_NODES:
            raise ValueError("graph too large")
        queue.extend(node.neighbors)
    return list(seen.values())


def from_graph(start):
    nodes = graph_nodes(start)
    if not nodes:
        return []
    adjacency = {n.val: [m.val for m in n.neighbors] for n in nodes}
    return [adjacency.get(i, []) for i in range(1, max(adjacency) + 1)]


def unlink(*roots):
    """Cut the links between ListNode, TreeNode and Node objects, one node at a time.

    Freeing a long chain lets CPython free each node from inside the previous one,
    which overflows the browser's stack in Pyodide at a few thousand nodes.
    """
    stack = list(roots)
    seen = set()
    while stack:
        obj = stack.pop()
        if isinstance(obj, (list, tuple)):
            stack.extend(obj)
        elif isinstance(obj, dict):
            stack.extend(obj.values())
        elif isinstance(obj, (ListNode, TreeNode, Node)) and id(obj) not in seen:
            seen.add(id(obj))
            if isinstance(obj, ListNode):
                stack.append(obj.next)
                obj.next = None
            elif isinstance(obj, TreeNode):
                stack += [obj.left, obj.right]
                obj.left = obj.right = None
            else:
                neighbors = obj.neighbors
                obj.neighbors = []
                if isinstance(neighbors, list):
                    stack.extend(neighbors)


def node_value(node):
    return None if node is None else node.val


CONVERT_IN = {
    "ListNode": to_list_node,
    "ListNode[]": lambda lists: [to_list_node(v) for v in lists],
    "TreeNode": to_tree,
    "Node": to_graph,
}
CONVERT_OUT = {
    "ListNode": from_list_node,
    "TreeNode": from_tree,
    "Node": from_graph,
    "TreeNode.val": node_value,
}


def find_tree_node(root, val):
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.val == val:
            return node
        stack.extend((node.left, node.right))
    return None


# ---- comparing results ----
def normalize(value):
    """Make the value JSON-shaped (tuples -> lists, etc.) so comparison is fair.

    NaN and Infinity become strings, because JavaScript's JSON.parse rejects them.
    """
    try:
        return json.loads(json.dumps(value, allow_nan=False))
    except (TypeError, ValueError, RecursionError):
        return repr(value)


def _key(value):
    return json.dumps(value, sort_keys=True)


def close(got, expected):
    """Equal, allowing for rounding in decimal numbers."""
    if isinstance(got, list) and isinstance(expected, list):
        return len(got) == len(expected) and all(map(close, got, expected))
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in (got, expected)):
        return got == expected
    return math.isclose(got, expected, rel_tol=1e-5, abs_tol=1e-5)


def matches(got, expected, meta, case_input):
    mode = meta.get("compare", "exact")
    try:
        if mode == "approx":
            return close(got, expected)
        if mode == "unordered":
            return sorted(got, key=_key) == sorted(expected, key=_key)
        if mode == "unordered_nested":
            canon = lambda xs: sorted((sorted(x, key=_key) if isinstance(x, list) else x for x in xs), key=_key)
            return canon(got) == canon(expected)
        if mode == "checker":
            namespace = {}
            exec(meta["checker"], namespace)
            return bool(namespace["check"](copy.deepcopy(case_input), got, expected))
    except Exception:
        return False
    return got == expected


# ---- running ----
def user_traceback(exc, code):
    """Format an exception showing only frames from the user's code."""
    source = code.splitlines()
    lines = ["Traceback (most recent call last):\n"]
    frames = [f for f in traceback.extract_tb(exc.__traceback__) if f.filename == FILENAME]
    skipped = len(frames) - MAX_FRAMES
    if skipped > 0:  # runaway recursion: the error at the end matters more than every call
        frames = frames[-MAX_FRAMES:]
        lines.append(f"  ... {skipped} earlier calls not shown\n")
    for f in frames:
        lines.append(f"  Line {f.lineno}, in {f.name}\n")
        if 0 < f.lineno <= len(source):
            lines.append(f"    {source[f.lineno - 1].strip()}\n")
    lines.extend(traceback.format_exception_only(type(exc), exc))
    return "".join(lines)


def verdict(status, message=None, cases=None, passed=0, total=0, runtime_ms=None):
    return {
        "status": status,
        "message": message,
        "cases": cases or [],
        "passed": passed,
        "total": total,
        "runtime_ms": runtime_ms,
    }


def provide_names():
    """Names LeetCode makes available without imports. Python's own built-ins always win."""
    names = {}
    for module_name in ("math", "operator", "string", "itertools", "functools", "collections", "heapq", "bisect", "random"):
        module = importlib.import_module(module_name)
        names[module_name] = module
        if module_name != "random":
            public = getattr(module, "__all__", None) or [n for n in dir(module) if not n.startswith("_")]
            names.update((n, getattr(module, n)) for n in public)
    for name, value in names.items():
        if not hasattr(builtins, name):
            setattr(builtins, name, value)


def load_target(code, meta):
    """The method to call, or for design and roundtrip problems the class."""
    provide_names()
    # As on LeetCode, ListNode, TreeNode and typing names (List, Optional, ...) exist without imports.
    for name, cls in GIVEN.items():
        setattr(builtins, name, cls)
    for typing_name in typing.__all__:
        if not hasattr(builtins, typing_name):
            setattr(builtins, typing_name, getattr(typing, typing_name))

    class_name = meta.get("class", "Solution")
    module = types.ModuleType("solution")
    sys.modules["solution"] = module  # dataclasses and friends look the module up by name
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(code, FILENAME, "exec", dont_inherit=True), module.__dict__)
        if name := meta.get("function"):
            if not callable(getattr(module, name, None)):
                raise NameError(f"your code must define a function named {name}")
            return getattr(module, name)
        if not hasattr(module, class_name):
            raise NameError(f"your code must define a class named {class_name}")
        cls = getattr(module, class_name)
        if meta.get("kind", "method") != "method":
            return cls
        return getattr(cls(), meta["method"])


def convert_args(raw, meta):
    arg_types = meta.get("arg_types", {})
    args = {k: CONVERT_IN[arg_types[k]](v) if arg_types.get(k) in CONVERT_IN else v for k, v in raw.items()}
    cycle = meta.get("cycle_arg")  # {"list": "head", "pos": "pos"}: link the tail back to node `pos`
    if cycle:
        pos = args.pop(cycle["pos"])
        head = args[cycle["list"]]
        if head is not None and pos >= 0:
            tail, target = head, None
            index = 0
            while True:
                if index == pos:
                    target = tail
                if tail.next is None:
                    break
                tail = tail.next
                index += 1
            tail.next = target
    for name, tree_arg in meta.get("node_args", {}).items():  # values that stand for nodes of a tree
        args[name] = find_tree_node(args[tree_arg], args[name])
    return args


def call(target, args, meta):
    kind = meta.get("kind", "method")
    if kind == "design":
        obj = None
        out = []
        for i, (op, op_args) in enumerate(zip(args["operations"], args["arguments"])):
            if i == 0:
                obj = target(*op_args)
                out.append(None)
            else:
                out.append(getattr(obj, op)(*op_args))
        return out
    if kind == "roundtrip":
        encode, decode = meta["methods"]
        (value,) = args.values()
        obj = target()
        encoded = getattr(obj, encode)(value)
        if encoded is not None and not isinstance(encoded, str):
            raise TypeError(f"{encode} must return a string, not {type(encoded).__name__}")
        return getattr(obj, decode)(encoded)
    got = target(**args)
    if meta.get("returns_arg"):  # the solution changes an argument in place
        got = args[meta["returns_arg"]]
    return got


def run_case(target, case, meta, code):
    out_convert = CONVERT_OUT.get(meta.get("return_type"))
    entry = {"input": case["input"], "expected": case["expected"], "hidden": case.get("hidden", False)}
    buf = io.StringIO()
    start = time.perf_counter()
    args = got = None
    try:
        # Deep-copy through JSON so a solution that edits its input doesn't change what we display.
        args = convert_args(json.loads(json.dumps(case["input"])), meta)
        originals = {id(n) for n in graph_nodes(args.get(meta["fresh_output"]))} if meta.get("fresh_output") else set()
        with contextlib.redirect_stdout(buf):
            got = call(target, args, meta)
        entry["time_ms"] = (time.perf_counter() - start) * 1000
        if originals and any(id(n) in originals for n in graph_nodes(got)):
            raise ValueError("the result reuses nodes from the input; return a copy made of new nodes")
        entry["output"] = normalize(out_convert(got) if out_convert else got)
        entry["passed"] = matches(entry["output"], case["expected"], meta, case["input"])
    except (Exception, SystemExit) as exc:
        entry.setdefault("time_ms", (time.perf_counter() - start) * 1000)
        entry["error"] = user_traceback(exc, code)
        entry["passed"] = False
    finally:
        unlink(args, got)
    entry["stdout"] = buf.getvalue()[:MAX_STDOUT]
    return entry


def run_solution(code, meta, tests, include_hidden=True):
    """Run `code` against `tests`. Returns a verdict plus per-case results."""
    try:
        target = load_target(code, meta)
    except SyntaxError as exc:
        return verdict("Compile Error", "".join(traceback.format_exception_only(type(exc), exc)))
    except (Exception, SystemExit) as exc:
        return verdict("Compile Error", user_traceback(exc, code))

    selected = [t for t in tests if include_hidden or not t.get("hidden")]
    cases = [run_case(target, case, meta, code) for case in selected]
    passed = sum(c["passed"] for c in cases)
    if any("error" in c for c in cases):
        status = "Runtime Error"
    elif passed == len(cases):
        status = "Accepted"
    else:
        status = "Wrong Answer"
    return verdict(
        status,
        cases=cases,
        passed=passed,
        total=len(cases),
        runtime_ms=round(sum(c["time_ms"] for c in cases), 3),
    )


def run_json(code, meta_json, tests_json, include_hidden):
    """Entry point for worker.js.

    Takes the raw file text, because parsing it in JavaScript first would turn
    1.0 into 1 and round integers above 2**53.
    """
    return json.dumps(run_solution(code, json.loads(meta_json), json.loads(tests_json), include_hidden))
