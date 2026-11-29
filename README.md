# Learno

A local, LeetCode-style practice studio for interview prep.

## Run it

Needs [Python 3.10+](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"** in the installer.

**Windows:** double-click `start.bat` (or run it from a terminal).
**macOS/Linux:** `./start.sh`

The first run creates a `.venv` and installs dependencies. Then it serves http://localhost:8000 (on Windows the browser opens automatically). Stop it with Ctrl+C.

<details><summary>Manual setup</summary>

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate        # macOS/Linux
pip install -r requirements.txt
python -m uvicorn learno.main:app --reload
```
</details>

- **Run** (Ctrl+Enter): runs the example tests.
- **Submit** (Ctrl+Shift+Enter): runs all tests, including hidden ones, and saves the submission to `data/submissions.jsonl`.
- Your code is saved per problem in the browser.

As on LeetCode, `ListNode` and `typing` names (`List`, `Optional`, ...) are available without imports. `print()` output appears under "Stdout".

> Your code runs in a separate process with a 10s time limit and (on Linux only) a 1 GB memory limit. It is **not** sandboxed, so only run code you wrote.

## Add a problem

Create `problems/<slug>/` containing:

| File | Contents |
|---|---|
| `meta.json` | `title`, `difficulty`, `tags`, `method`, plus optional `arg_types` (e.g. `{"head": "ListNode"}`), `return_type`, `compare` (`"exact"` or `"unordered"`) |
| `description.md` | Problem statement (Markdown) |
| `starter.py` | Starting code with `class Solution` |
| `tests.json` | `[{"input": {...}, "expected": ..., "hidden": true?}]` |

## Tests

```bash
python -m pytest
```

CI runs them on Windows, macOS and Linux.

## Roadmap

1. ~~Runner, tests, starter problems~~
2. Runtime comparison against reference solutions of different complexities
3. Empirical time-complexity estimate
4. Local AI coach (Ollama) that helps without giving answers
