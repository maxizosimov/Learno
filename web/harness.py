"""Runs a user's solution against test cases and returns a verdict.

In the app this file is loaded by worker.js and runs inside Pyodide (Python in
the browser). It only uses the standard library, so the tests run it in normal
Python too. It doesn't enforce the time limit: runner.js does, by killing the worker.
"""

import builtins
import contextlib
import io
import json
import sys
import time
import traceback
import types
import typing

FILENAME = "solution.py"
MAX_FRAMES = 6
MAX_NODES = 100_000
MAX_STDOUT = 2_000


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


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


CONVERT_IN = {"ListNode": to_list_node}
CONVERT_OUT = {"ListNode": from_list_node}


def normalize(value):
    """Make the value JSON-shaped (tuples -> lists, etc.) so comparison is fair.

    NaN and Infinity become strings, because JavaScript's JSON.parse rejects them.
    """
    try:
        return json.loads(json.dumps(value, allow_nan=False))
    except (TypeError, ValueError, RecursionError):
        return repr(value)


def matches(got, expected, mode):
    if mode == "unordered":
        try:
            return sorted(got) == sorted(expected)
        except TypeError:
            return False
    return got == expected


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


def load_method(code, name):
    # Mimic LeetCode: ListNode and typing names (List, Optional, ...) exist without imports.
    builtins.ListNode = ListNode
    for typing_name in typing.__all__:
        if not hasattr(builtins, typing_name):
            setattr(builtins, typing_name, getattr(typing, typing_name))

    module = types.ModuleType("solution")
    sys.modules["solution"] = module  # dataclasses and friends look the module up by name
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(code, FILENAME, "exec", dont_inherit=True), module.__dict__)
        if not hasattr(module, "Solution"):
            raise NameError("your code must define a class named Solution")
        return getattr(module.Solution(), name)


def run_case(fn, case, meta, code):
    arg_types = meta.get("arg_types", {})
    out_convert = CONVERT_OUT.get(meta.get("return_type"))
    entry = {"input": case["input"], "expected": case["expected"], "hidden": case.get("hidden", False)}
    # Deep-copy through JSON so a solution that edits its input doesn't change what we display.
    args = {
        k: CONVERT_IN[arg_types[k]](v) if arg_types.get(k) in CONVERT_IN else v
        for k, v in json.loads(json.dumps(case["input"])).items()
    }
    buf = io.StringIO()
    start = time.perf_counter()
    try:
        with contextlib.redirect_stdout(buf):
            got = fn(**args)
        entry["time_ms"] = (time.perf_counter() - start) * 1000
        entry["output"] = normalize(out_convert(got) if out_convert else got)
        entry["passed"] = matches(entry["output"], case["expected"], meta.get("compare", "exact"))
    except (Exception, SystemExit) as exc:
        entry.setdefault("time_ms", (time.perf_counter() - start) * 1000)
        entry["error"] = user_traceback(exc, code)
        entry["passed"] = False
    entry["stdout"] = buf.getvalue()[:MAX_STDOUT]
    return entry


def run_solution(code, meta, tests, include_hidden=True):
    """Run `code` against `tests`. Returns a verdict plus per-case results."""
    try:
        fn = load_method(code, meta["method"])
    except SyntaxError as exc:
        return verdict("Compile Error", "".join(traceback.format_exception_only(type(exc), exc)))
    except (Exception, SystemExit) as exc:
        return verdict("Compile Error", user_traceback(exc, code))

    selected = [t for t in tests if include_hidden or not t.get("hidden")]
    cases = [run_case(fn, case, meta, code) for case in selected]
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
