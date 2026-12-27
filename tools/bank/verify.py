"""Runs every reference solution against its tests, in parallel and inside a sandbox."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WORKER = Path(__file__).with_name("worker.py")
HARNESS = Path(__file__).resolve().parents[2] / "web" / "harness.py"
PROFILE = '(version 1)(allow default)(deny network*)(deny file-write*)(allow file-write* (literal "/dev/null"))(deny process-fork)'
CHUNK = 20
CHUNK_TIMEOUT = 600


def sandbox_command():
    """How to start Python with no network and no file writes, or None if this computer can't."""
    python = [sys.executable, "-I", "-B", str(WORKER)]
    if shutil.which("sandbox-exec"):
        return ["sandbox-exec", "-p", PROFILE, *python]
    if shutil.which("bwrap"):
        return ["bwrap", "--ro-bind", "/", "/", "--dev", "/dev", "--unshare-all", "--die-with-parent", *python]
    return None


def check_chunk(command, chunk):
    payload = "".join(json.dumps(q) + "\n" for q in chunk)
    environment = {"PATH": os.environ.get("PATH", ""), "PYTHONHASHSEED": "0"}
    with tempfile.TemporaryFile("w+", encoding="utf-8") as out:
        try:
            subprocess.run(
                command, input=payload, stdout=out, stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
                timeout=CHUNK_TIMEOUT, env=environment,
            )
        except subprocess.TimeoutExpired:
            pass
        out.seek(0)
        verdicts = [json.loads(line) for line in out if line.endswith("\n")]
    if len(verdicts) < len(chunk):  # it crashed on the next one; carry on after it
        crashed = chunk[len(verdicts)]
        verdicts.append({"slug": crashed["slug"], "ok": False, "why": "reference crashes"})
        if rest := chunk[len(verdicts):]:
            verdicts += check_chunk(command, rest)
    return verdicts


def fingerprint(question):
    """Changes when the question or the code that checks it changes."""
    digest = hashlib.sha256(json.dumps(question, sort_keys=True).encode())
    for path in (WORKER, WORKER.with_name("mutate.py"), HARNESS):
        digest.update(path.read_bytes())
    return digest.hexdigest()


def verify(questions, command, cache_path, on_progress=lambda done: None):
    """{slug: verdict} for every question. Unchanged questions reuse the verdict from last time."""
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
    prints = {q["slug"]: fingerprint(q) for q in questions}
    verdicts = {slug: cache[key] for slug, key in prints.items() if key in cache}
    waiting = [q for q in questions if q["slug"] not in verdicts]
    chunks = [waiting[i : i + CHUNK] for i in range(0, len(waiting), CHUNK)]
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) - 2)) as pool:  # leave the computer usable
        for result in pool.map(lambda chunk: check_chunk(command, chunk), chunks):
            verdicts.update((v["slug"], v) for v in result)
            on_progress(len(verdicts))
    cache_path.write_text(json.dumps({prints[slug]: v for slug, v in verdicts.items()}), encoding="utf-8")
    return verdicts
