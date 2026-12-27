"""Runs a multi-file exercise against its tests. Loaded by worker.js next to harness.py.

An exercise has files the learner edits and two test files, visible and hidden. Each
`test_*` function is one test; its docstring is the title shown in the app. Tests can use
`eq(got, expected)` and `raises(ErrorType, function, *args)`, which explain what went wrong.
"""

import contextlib
import importlib
import io
import json
import sys
import tempfile
import time
import traceback
from pathlib import Path

MAX_STDOUT = 2_000
MAX_VALUE = 400
MAX_FRAMES = 6


def short(value):
    text = repr(value)
    return text if len(text) <= MAX_VALUE else text[:MAX_VALUE] + "…"


def eq(got, expected):
    if got != expected:
        raise AssertionError(f"expected {short(expected)}\n     got {short(got)}")


def raises(kind, function, *args, **kwargs):
    try:
        got = function(*args, **kwargs)
    except kind as exc:
        return exc
    raise AssertionError(f"expected {kind.__name__}, but it returned {short(got)}")


def explain(exc, root):
    """The error, with the lines from the exercise's files that led to it."""
    if isinstance(exc, SyntaxError):
        return "".join(traceback.format_exception_only(type(exc), exc)).replace(str(root) + "/", "")
    lines = []
    for frame in traceback.extract_tb(exc.__traceback__):
        path = Path(frame.filename)
        if path.is_relative_to(root) and frame.name not in ("eq", "raises"):
            where = "the test" if path.name.startswith("test_") else path.relative_to(root).as_posix()
            lines.append(f"  {where}, line {frame.lineno}, in {frame.name}\n    {frame.line}\n")
    if len(lines) > MAX_FRAMES:
        lines = [f"  ... {len(lines) - MAX_FRAMES} earlier calls not shown\n", *lines[-MAX_FRAMES:]]
    return "".join(lines) + "".join(traceback.format_exception_only(type(exc), exc))


def forget(names):
    """Unload the exercise's modules, so every test starts from fresh ones."""
    for name in list(sys.modules):
        if name.split(".")[0] in names:
            del sys.modules[name]


def run_test(module_name, test_name, hidden, root, names):
    forget(names)
    output = io.StringIO()
    case = {"title": test_name, "hidden": hidden, "passed": False}
    start = time.perf_counter()
    try:
        with contextlib.redirect_stdout(output):
            module = importlib.import_module(module_name)
            vars(module).update(eq=eq, raises=raises)
            test = getattr(module, test_name)
            case["title"] = (test.__doc__ or test_name).strip()
            start = time.perf_counter()
            test()
        case["passed"] = True
    except (Exception, SystemExit) as exc:
        case["error"] = explain(exc, root)
    case["time_ms"] = (time.perf_counter() - start) * 1000
    case["stdout"] = output.getvalue()[:MAX_STDOUT]
    return case


def test_names(source):
    return [line[4 : line.index("(")] for line in source.splitlines() if line.startswith("def test_")]


def run_exercise(files, visible, hidden, include_hidden=True):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder).resolve()
        suites = [("test_visible", visible, False)] + ([("test_hidden", hidden, True)] if include_hidden else [])
        for name, text in {**files, **{f"{m}.py": source for m, source, _ in suites}}.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        names = {Path(name).parts[0].removesuffix(".py") for name in files} | {m for m, _, _ in suites}
        writes_bytecode, sys.dont_write_bytecode = sys.dont_write_bytecode, True
        sys.path.insert(0, str(root))
        importlib.invalidate_caches()
        try:
            cases = [run_test(m, t, secret, root, names) for m, source, secret in suites for t in test_names(source)]
        finally:
            sys.path.remove(str(root))
            sys.dont_write_bytecode = writes_bytecode
            forget(names)
    passed = sum(c["passed"] for c in cases)
    return {
        "status": "Accepted" if passed == len(cases) else "Tests failed",
        "message": None,
        "cases": cases,
        "passed": passed,
        "total": len(cases),
        "runtime_ms": round(sum(c["time_ms"] for c in cases), 3),
    }


def run_exercise_json(files_json, tests_json, include_hidden):
    """Entry point for worker.js."""
    tests = json.loads(tests_json)
    return json.dumps(run_exercise(json.loads(files_json), tests["visible"], tests["hidden"], include_hidden))
