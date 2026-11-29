"""Runs user code in a separate process with a time limit and collects results."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from .problems import Problem

HARNESS = Path(__file__).with_name("harness.py")
MEMORY_LIMIT_BYTES = 1024 * 1024 * 1024  # 1 GB


def _limit_memory():
    try:
        import resource

        resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT_BYTES, MEMORY_LIMIT_BYTES))
    except (ImportError, ValueError, OSError):
        pass  # limit not supported here; run without it


def run_solution(code: str, problem: Problem, cases: list[dict], timeout: float = 10.0) -> dict:
    """Run `code` against `cases`. Returns a verdict plus per-case results."""
    payload = {
        "method": problem.method,
        "arg_types": problem.arg_types,
        "return_type": problem.return_type,
        "compare": problem.compare,
        "cases": cases,
    }
    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)
        (workdir / "solution.py").write_text(code, encoding="utf-8")
        try:
            proc = subprocess.run(
                [sys.executable, "-I", str(HARNESS), str(workdir)],
                input=json.dumps(payload),
                capture_output=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
                cwd=workdir,
                preexec_fn=_limit_memory if sys.platform.startswith("linux") else None,
            )
        except subprocess.TimeoutExpired:
            return _verdict("Time Limit Exceeded", message=f"Your code ran longer than {timeout:g}s.")

        result_file = workdir / "result.json"
        if not result_file.exists():
            message = proc.stderr.strip()[-2000:] or f"Process exited with code {proc.returncode}."
            if "MemoryError" in message:
                return _verdict("Memory Limit Exceeded", message=message)
            return _verdict("Runtime Error", message=message)
        result = json.loads(result_file.read_text(encoding="utf-8"))

    if result["compile_error"]:
        return _verdict("Compile Error", message=result["compile_error"])

    case_results = result["cases"]
    passed = sum(c["passed"] for c in case_results)
    if any("error" in c for c in case_results):
        status = "Runtime Error"
    elif passed == len(case_results):
        status = "Accepted"
    else:
        status = "Wrong Answer"
    return _verdict(
        status,
        cases=case_results,
        passed=passed,
        total=len(case_results),
        runtime_ms=round(sum(c["time_ms"] for c in case_results), 3),
    )


def _verdict(status, message=None, cases=None, passed=0, total=0, runtime_ms=None):
    return {
        "status": status,
        "message": message,
        "cases": cases or [],
        "passed": passed,
        "total": total,
        "runtime_ms": runtime_ms,
    }
