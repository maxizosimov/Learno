#!/usr/bin/env bash
# One-click start for macOS/Linux: creates a virtual env, installs deps, runs Learno.
set -e
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
source .venv/bin/activate
python -m pip install -q -r requirements.txt
echo "Open http://localhost:8000"
python -m uvicorn learno.main:app --reload
