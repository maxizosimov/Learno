"""Checks converted questions. Started by verify.py inside a sandbox: it runs downloaded code.

Reads one question per line (JSON) on stdin and writes one verdict per line on stdout.
"""

import json
import os
import signal
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "web"), str(ROOT / "tools")]
import harness  # noqa: E402
from bank.mutate import mutants  # noqa: E402

SOLUTION_SECONDS = 4
MAX_RUNTIME_MS = 1500  # Python in the browser is several times slower and has a 10 s limit
MUTANTS = 10
MAX_FAILING = 0.6  # a bug that breaks nearly every test is too easy to spot


class TooSlow(BaseException):
    """Not an Exception, so the harness doesn't report it as the solution's own error."""


def on_alarm(*_):
    raise TooSlow


def run(code, question, seconds):
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        return harness.run_solution(code, question["meta"], question["tests"])
    except (TooSlow, RecursionError, MemoryError):
        return None
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def find_bug(question, runtime_ms):
    """The least obvious one-token bug: it passes the most tests without passing all of them."""
    seconds = 0.2 + 4 * runtime_ms / 1000  # a bug that loops forever is no use, so don't wait for it
    best = None
    for code in mutants(question["solution"], MUTANTS):
        result = run(code, question, seconds)
        if not result or result["status"] != "Wrong Answer":
            continue
        failing = [i for i, c in enumerate(result["cases"]) if not c["passed"]]
        if best is None or len(failing) < len(best["failing"]):
            best = {"code": code, "failing": failing}
    return best if best and len(best["failing"]) <= MAX_FAILING * len(question["tests"]) else None


def check(question):
    result = run(question["solution"], question, SOLUTION_SECONDS)
    if result is None:
        return {"ok": False, "why": "reference too slow"}
    if result["status"] != "Accepted":
        return {"ok": False, "why": "reference fails its tests"}
    if result["runtime_ms"] > MAX_RUNTIME_MS:
        return {"ok": False, "why": "reference too slow"}
    starter = run(question["starter"], question, SOLUTION_SECONDS)
    if starter is None or starter["status"] == "Accepted":
        return {"ok": False, "why": "empty code passes"}
    return {"ok": True, "bug": find_bug(question, result["runtime_ms"])}


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, on_alarm)
    # Solutions may print; keep the reply channel to ourselves.
    out = os.fdopen(os.dup(1), "w", encoding="utf-8")
    os.dup2(2, 1)
    for line in sys.stdin:
        question = json.loads(line)
        out.write(json.dumps({"slug": question["slug"], **check(question)}) + "\n")
        out.flush()
