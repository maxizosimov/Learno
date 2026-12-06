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

The **Coach** tab has two modes:

- **Problem coach** sees the problem, your code and your latest test result, and gives hints rather than solutions.
- **Python help** answers any Python question ("how do I split a string?", "does Python have hashmaps?") with a short example.

The model always runs on your own device. Pick where:

- **In this browser**: no install. Press **Load** once to download the model (1 to 5 GB) into the browser; after that it starts by itself in a few seconds. Needs WebGPU, so use Chrome or Edge on a computer.
- **Ollama on this computer**: install [Ollama](https://ollama.com/download), download a model with `ollama pull <model>`, then pick it in the tab. **Think first** appears for models that support it; answers are often better but slower.

Coach mode is told to give hints rather than solutions, but small models don't always follow that.

### Using the coach from the website version

The in-browser model works on the website with no setup. For Ollama: it accepts pages on `localhost` by default, but blocks other websites, so you need to allow yours. On Windows, run this with your own site's address, then quit Ollama from the system tray and open it again:

```powershell
setx OLLAMA_ORIGINS "https://<your-username>.github.io"
```

On macOS, set `OLLAMA_ORIGINS` to the same address in the environment Ollama starts with (for example in a LaunchAgent), then restart Ollama.

- Use only the address, with no path after it. This gives every page on that address access to your Ollama. Don't use `*`, which would allow any website.
- On Windows, `setx` replaces any value `OLLAMA_ORIGINS` already has.
- Your browser may ask to let the site reach your local network or device. Choose Allow. Some browsers, such as Safari, may block the connection; if so, use Chrome or Edge, or run the app locally.
- `localhost` always means the device you're using, so on your phone the coach can't reach Ollama on your PC.

## Problems

75 problems covering the topics interviews ask about most, grouped by topic in the problem picker: arrays and hashing, two pointers, sliding window, stack, binary search, linked lists, trees, tries, heaps, backtracking, graphs, dynamic programming, greedy, intervals, matrices and bit manipulation.

## Add a problem

Problems are generated from short definitions in `tools/problemgen/`. Each definition has a description, starter code, a reference solution and test inputs. The build runs the reference solution to compute every expected output, then checks that the reference is accepted and the starter code isn't:

```bash
python tools/build_problems.py              # rebuild everything
python tools/build_problems.py word_break   # rebuild one problem
```

Each problem becomes a folder `web/problems/<slug>/`:

| File | Contents |
|---|---|
| `meta.json` | `title`, `difficulty`, `category`, `tags`, plus how to run it (below) |
| `description.md` | Problem statement (Markdown) |
| `starter.py` | Starting code |
| `tests.json` | `[{"input": {...}, "expected": ..., "hidden": true?}]` |

How `meta.json` says to run a problem:

- `method`: calls `Solution().<method>(**input)`. `arg_types` and `return_type` convert arrays to `ListNode`, `ListNode[]`, `TreeNode` (level order) or `Node` (adjacency list); `TreeNode.val` returns a node's value.
- `kind: "design"` with `class`: runs a list of `operations` and `arguments`, like LeetCode's design problems.
- `kind: "roundtrip"` with `class` and `methods`: checks that `decode(encode(x))` gives back `x`, and that the encoded form is a string.
- `compare`: `exact` (default), `unordered`, `unordered_nested` (inner lists in any order too) or `checker`, which runs a `check(input, output, expected)` function from `meta.json` for problems with several valid answers.
- Also: `returns_arg` for in-place problems, `cycle_arg` for linked lists with a cycle, `node_args` for arguments that name tree nodes, and `fresh_output` to reject a "copy" that reuses input nodes.

Hidden tests are only hidden in the app. Anyone can read them, and the reference solutions in `tools/`, on GitHub.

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
