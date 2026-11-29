"""Runs inside a separate Python process to execute a user's solution.

Usage: python -I harness.py <workdir>
  - <workdir>/solution.py  : the user's code (must define class Solution)
  - stdin                  : JSON payload (method, arg types, test cases)
  - <workdir>/result.json  : JSON results written here (stdout is left to the user)
"""

import builtins
import contextlib
import importlib.util
import io
import json
import os
import sys
import time
import traceback
import typing
from pathlib import Path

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
    """Make the value JSON-shaped (tuples -> lists, etc.) so comparison is fair."""
    try:
        return json.loads(json.dumps(value))
    except (TypeError, ValueError):
        return repr(value)


def matches(got, expected, mode):
    if mode == "unordered":
        try:
            return sorted(got) == sorted(expected)
        except TypeError:
            return False
    return got == expected


def user_traceback(exc, solution_path):
    """Format an exception showing only frames from the user's file."""
    target = os.path.normcase(os.path.abspath(solution_path))
    frames = [
        f for f in traceback.extract_tb(exc.__traceback__)
        if os.path.normcase(os.path.abspath(f.filename)) == target
    ]
    lines = ["Traceback (most recent call last):\n"]
    for f in frames:
        lines.append(f'  Line {f.lineno}, in {f.name}\n')
        if f.line:
            lines.append(f"    {f.line}\n")
    lines.extend(traceback.format_exception_only(type(exc), exc))
    return "".join(lines)


def main():
    workdir = Path(sys.argv[1])
    solution_path = str(workdir / "solution.py")
    # Read bytes and decode as UTF-8: Windows pipes otherwise use the local code page.
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    result = {"compile_error": None, "cases": []}

    # Mimic LeetCode: ListNode and typing names (List, Optional, ...) exist without imports.
    builtins.ListNode = ListNode
    for name in typing.__all__:
        if not hasattr(builtins, name):
            setattr(builtins, name, getattr(typing, name))

    try:
        spec = importlib.util.spec_from_file_location("solution", solution_path)
        module = importlib.util.module_from_spec(spec)
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(module)
        if not hasattr(module, "Solution"):
            raise NameError("your code must define a class named Solution")
        fn = getattr(module.Solution(), payload["method"])
    except SyntaxError as exc:
        result["compile_error"] = "".join(traceback.format_exception_only(type(exc), exc))
        return write(workdir, result)
    except Exception as exc:
        result["compile_error"] = user_traceback(exc, solution_path)
        return write(workdir, result)

    arg_types = payload.get("arg_types", {})
    out_convert = CONVERT_OUT.get(payload.get("return_type"))
    mode = payload.get("compare", "exact")

    for case in payload["cases"]:
        args = {
            k: CONVERT_IN[arg_types[k]](v) if arg_types.get(k) in CONVERT_IN else v
            for k, v in case["input"].items()
        }
        buf = io.StringIO()
        entry = {"input": case["input"], "expected": case["expected"], "hidden": case.get("hidden", False)}
        start = time.perf_counter()
        try:
            with contextlib.redirect_stdout(buf):
                got = fn(**args)
            entry["time_ms"] = (time.perf_counter() - start) * 1000
            got = normalize(out_convert(got) if out_convert else got)
            entry["output"] = got
            entry["passed"] = matches(got, case["expected"], mode)
        except Exception as exc:
            entry["time_ms"] = (time.perf_counter() - start) * 1000
            entry["error"] = user_traceback(exc, solution_path)
            entry["passed"] = False
        entry["stdout"] = buf.getvalue()[:MAX_STDOUT]
        result["cases"].append(entry)

    write(workdir, result)


def write(workdir, result):
    (workdir / "result.json").write_text(json.dumps(result), encoding="utf-8")


if __name__ == "__main__":
    main()
