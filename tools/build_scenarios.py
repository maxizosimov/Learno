"""Regenerate web/scenarios/ from the definitions in tools/scenariogen/.

Usage: python tools/build_scenarios.py
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from scenariogen import build, core, debug, design, extend  # noqa: E402,F401

if __name__ == "__main__":
    metas = core.build_all()
    print(f"Built {len(metas)}: " + ", ".join(f"{n} {kind}" for kind, n in Counter(m["kind"] for m in metas).items()))
