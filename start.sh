#!/usr/bin/env bash
# Serves the app on macOS/Linux. Python is only used as a simple file server here.
set -e
cd "$(dirname "$0")/web"
echo "Open http://localhost:8000"
python3 -m http.server 8000 --bind 127.0.0.1
