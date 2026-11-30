# Learno

A LeetCode-style practice studio for interview prep. Your Python code runs **in the browser** using [Pyodide](https://pyodide.org), so you don't need to install Python. The optional AI coach uses a **local model** on your own PC through [Ollama](https://ollama.com).

## Run it

**Windows:** double-click `start.bat`. There's nothing to install. It serves the app at http://localhost:8000 and opens your browser. Press Ctrl+C to stop it. If port 8000 is taken, run `start.bat -Port 8001`.

**macOS/Linux:** run `./start.sh` and open http://localhost:8000. It uses `python3` as a simple file server.

**As a website:** the app is just the static files in `web/`. To publish it with GitHub Pages, go to **Settings → Pages**, set **Source** to **GitHub Actions**, then merge to `main`. The `pages` workflow publishes it on every push to `main`.

You need internet access, because Pyodide, the editor and the Markdown libraries load from CDNs. Python can take a few seconds to load the first time.

## Use it

- **Run** (Ctrl+Enter): runs the example tests.
- **Submit** (Ctrl+Shift+Enter): runs all tests, including hidden ones, and saves the submission.
- Your code for each problem and your last 200 submissions are stored in this browser. Clearing the site's data deletes them. They aren't shared between browsers, or between the local and website versions.

As on LeetCode, `ListNode` and `typing` names (`List`, `Optional`, ...) are available without imports. `print()` output appears under "Stdout".

Each run starts with a fresh copy of Python in a background worker, with a 10-second time limit. Python in the browser is slower than normal Python, and browsers limit timer precision, so very short times are approximate.

> Your code can't read files on your PC, but it isn't fully sandboxed: it can make network requests and use some of this site's browser storage. Only run code you trust.

## AI coach

1. Install [Ollama](https://ollama.com/download) and start it.
2. Download a model with `ollama pull <model>`. Models that fit fully in your GPU's memory are much faster.
3. Open the **Coach** tab and pick your model.

With each question, the page sends the problem, your current code and your latest test result straight to the Ollama address shown in the tab. By default that's `http://localhost:11434`, on your own PC. The coach is told to give hints rather than solutions, but a model may not always follow that. **Think first** appears for models that support it; answers are often better but slower.

### Using the coach from the website version

Ollama accepts pages on `localhost` by default, so the coach needs no extra setup when you use `start.bat`. It blocks other websites, so you need to allow yours. On Windows, run this with your own site's address, then quit Ollama from the system tray and open it again:

```powershell
setx OLLAMA_ORIGINS "https://<your-username>.github.io"
```

- Use only the address, with no path after it. This gives every page on that address access to your Ollama. Don't use `*`, which would allow any website.
- `setx` replaces any value `OLLAMA_ORIGINS` already has.
- Your browser may ask to let the site reach your local network or device. Choose Allow. Some browsers, such as Safari, may block the connection; if so, use Chrome or Edge, or run the app locally.
- `localhost` always means the device you're using, so on your phone the coach can't reach Ollama on your PC.

## Add a problem

Create `web/problems/<slug>/` with the files below, then add the slug to `web/problems/index.json`.

| File | Contents |
|---|---|
| `meta.json` | `title`, `difficulty`, `tags`, `method`, plus optional `arg_types` (e.g. `{"head": "ListNode"}`), `return_type`, `compare` (`"exact"` or `"unordered"`) |
| `description.md` | Problem statement (Markdown) |
| `starter.py` | Starting code with `class Solution` |
| `tests.json` | `[{"input": {...}, "expected": ..., "hidden": true?}]` |

Hidden tests are only hidden in the app. Anyone can read them in the site's files.

## Tests

The tests need Python 3.10+. They run `web/harness.py`, the same file the browser uses, in normal Python.

```bash
python -m pip install -r requirements.txt
python -m pytest
```

GitHub Actions runs them on Windows, macOS and Linux, and checks that the launchers serve the app on Windows and Linux. The browser parts (Pyodide, the time limit and the coach) don't have automated tests yet.

## Roadmap

1. ~~Runner, tests, starter problems~~
2. Runtime comparison against reference solutions of different complexities
3. Empirical time-complexity estimate
4. ~~Local AI coach (Ollama) that gives hints, not answers~~
