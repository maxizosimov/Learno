"""Regenerate web/problems/ from the definitions in tools/problemgen/.

Usage: python tools/build_problems.py [slug ...]    ("index" rebuilds only the list)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from problemgen import core  # noqa: E402
from problemgen import basics, arrays, lists_trees, graphs, dp_misc  # noqa: E402,F401

if __name__ == "__main__":
    core.build_all(set(sys.argv[1:]) or None)
