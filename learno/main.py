"""Learno web server. Run with:  uvicorn learno.main:app --reload"""

import json
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .problems import list_problems, load_problem
from .runner import run_solution

STATIC_DIR = Path(__file__).with_name("static")
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

app = FastAPI(title="Learno")


class CodeIn(BaseModel):
    code: str


def _get(slug: str):
    try:
        return load_problem(slug)
    except KeyError:
        raise HTTPException(404, f"No problem named {slug!r}")


@app.get("/api/problems")
def problems():
    return [p.summary() for p in list_problems()]


@app.get("/api/problems/{slug}")
def problem(slug: str):
    p = _get(slug)
    return {**p.summary(), "description": p.description, "starter_code": p.starter_code, "examples": p.examples}


# Plain `def` (not async): FastAPI runs these in a thread pool, so a slow
# solution doesn't block the server while the subprocess runs.
@app.post("/api/problems/{slug}/run")
def run(slug: str, body: CodeIn):
    p = _get(slug)
    return run_solution(body.code, p, p.examples)


@app.post("/api/problems/{slug}/submit")
def submit(slug: str, body: CodeIn):
    p = _get(slug)
    result = run_solution(body.code, p, p.tests)
    _save_submission(slug, body.code, result)
    return result


def _save_submission(slug: str, code: str, result: dict):
    DATA_DIR.mkdir(exist_ok=True)
    record = {
        "slug": slug,
        "time": time.time(),
        "status": result["status"],
        "passed": result["passed"],
        "total": result["total"],
        "runtime_ms": result["runtime_ms"],
        "code": code,
    }
    with open(DATA_DIR / "submissions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
