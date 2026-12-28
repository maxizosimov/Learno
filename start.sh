#!/usr/bin/env sh
# One-click start for macOS and Linux. Needs Python 3.10+. Options are passed on, e.g. ./start.sh --port 8001 --open
set -e
cd "$(dirname "$0")"
exec python3 server.py "$@"
