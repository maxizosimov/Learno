# Learno

A practice platform for software engineering interviews, made for one person. It keeps a record of what you get wrong, picks what to do next, and has a coach that helps with Python but never with the answer. Your code runs **in the browser** using [Pyodide](https://pyodide.org), and the coach uses a **local model** on your own computer.

## Run it

**macOS/Linux:** run `./start.sh` and open http://localhost:8000. It needs Python 3.10 or newer and nothing else. Use `./start.sh --port 8001 --open` for another port and to open the browser.

**Windows:** run `python server.py --open`. Without Python, double-click `start.bat`: that serves only the built-in questions and keeps your progress in the browser.

You need internet access, because Pyodide, the editor, the fonts and the Markdown libraries load from CDNs.

### Add the question bank

```bash
python3 tools/import_bank.py
```

This adds about 2,700 interview questions and 200 beginner problems with tests, and lists of which companies candidates say they were asked them at. It takes a few minutes the first time and downloads about 30 MB. Everything goes into `data/`, which Git ignores.

- **Keep `data/` to yourself.** The question texts belong to LeetCode and the company lists have no license, so they are for personal use on your computer and must not be committed or published.
- The beginner problems come from [MBPP](https://huggingface.co/datasets/google-research-datasets/mbpp) by Google Research (CC BY 4.0). Only the clear ones about the basics are kept, and some have a shorter title or an extra sentence. They show up as extra practice.
- The import runs every downloaded solution to check its tests, inside a sandbox without network access or file writes. That needs macOS, or Linux with `bwrap`.
- Questions are left out when their reference solution fails or is too slow, or when several answers are valid and the tests know only one.
- Running it again rebuilds the bank and leaves your progress alone.

## Use it

**Home** is a path of steps with one Start button. **Practice** has short coding questions. **Real world** has small programs to debug, extend, build and design. **Read** explains every topic. **Progress** shows your skills and common mistakes.

- **Run** (Ctrl+Enter) runs the visible tests. **Submit** (Ctrl+Shift+Enter) runs all of them.
- **Move on** saves a question as not solved, so it comes back later.
- **Interview conditions** (on the Practice and Real world pages) gives you a countdown, turns the coach off and hides the details of hidden tests.

### The path

Everything is in one order, from easiest to hardest, in five stages: Python basics, first interview patterns, linked data, searching and choosing, and dynamic programming. The stages are in `web/problems.js`.

- **Python basics** go step by step, each with a short reminder of the syntax. Solving the last three steps of a topic cleanly finishes it, so you can skip what you already know. Classes and recursion come later, right before the topics that need them.
- **Extra practice** follows the steps of a basics topic. You get one early when two steps in a row weren't clean.
- **Interview topics** have Easy, Medium and Hard. Three clean solves among your last five questions clear a level, and clearing Medium finishes a topic. A stage does every topic's Easy before any Medium, and Hard comes after all stages.
- **Within a level**, questions are sorted by how much there is to their solution (`tools/effort.py`). That's an estimate, so expect a few surprises.

### Readings

There is a short reading for every topic, with examples, common mistakes and links to good free pages. You find them under **Read**, beside every question in the **Reading** tab, and with each topic on Home and Practice.

- When code fails, **What does this mean?** opens the explanation for that kind of mistake.
- On interview questions the reading stays closed until you ask for it, because the technique is a hint. Reading never counts against a clean solve.
- They are Markdown files in `web/guides/`. The tests run every example and compare what it prints with the comment next to it.

### How it picks

- You get the first thing on the path you haven't cleared. Within a level it moves from the easiest third to the hardest as you solve cleanly, and prefers topics you struggled with and questions asked most often.
- A **clean solve** is solved without the coach, with at most two failed submits, within 20 (Basic), 15 (Easy), 30 (Medium) or 50 minutes (Hard). Real-world exercises have their own times.
- Anything that wasn't clean comes back after three days.

These are fixed rules in `web/skills.js`. **Explain my pattern** asks the local model to describe your record in words, but it doesn't decide anything.

### Where your progress is

In `data/progress.db` when you use `server.py`, otherwise in the browser. Code you're working on is always kept in the browser.

> Your code can't read files on your computer, but it isn't fully sandboxed: it can make network requests and use some of this site's browser storage. Only run code you trust.

## Coach

The **Coach** tab explains errors, syntax and how Python works. It's built to not help with the question itself:

- The model isn't told the question. It gets your code and your last error, with the function's name replaced.
- Requests for hints, approaches or solutions are answered without asking the model.
- Every reply is checked before you see it. Replies with too much code, with code for your question, or that name an approach you haven't mentioned are blocked.

The checks are in `web/guard.js`. They are strict but not perfect: a model can still give something away in words they don't recognise.

Pick where the model runs:

- **Ollama on this computer**: install [Ollama](https://ollama.com/download), download a model with `ollama pull <model>`, then pick it in the tab. Pick one that leaves a few GB of memory free, or everything gets slow.
- **In this browser**: press **Load** once to download the model (1 to 5 GB). Needs WebGPU, so use Chrome or Edge on a computer.

## As a website

The app also works as the static files in `web/`, with only the built-in questions and exercises. To publish it with GitHub Pages, go to **Settings → Pages**, set **Source** to **GitHub Actions**, then merge to `main`.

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

## Built-in questions

146 small steps for Python basics, and 75 questions covering the topics interviews ask about most, grouped by topic: arrays and hashing, two pointers, sliding window, stack, binary search, linked lists, trees, tries, heaps, backtracking, graphs, dynamic programming, greedy, intervals, matrices and bit manipulation.

## Add a problem

Problems are generated from short definitions in `tools/problemgen/`. The Python basics are in `basics.py`, in the order the app shows them. Each definition has a description, starter code, a reference solution and test inputs. The build runs the reference solution to compute every expected output, then checks that the reference is accepted and the starter code isn't:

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
- `function`: calls a plain function with that name instead of a method.
- `kind: "design"` with `class`: runs a list of `operations` and `arguments`, like LeetCode's design problems.
- `kind: "roundtrip"` with `class` and `methods`: checks that `decode(encode(x))` gives back `x`, and that the encoded form is a string.
- `compare`: `exact` (default), `approx` (decimal numbers), `unordered`, `unordered_nested` (inner lists in any order too) or `checker`, which runs a `check(input, output, expected)` function from `meta.json` for problems with several valid answers.
- Also: `returns_arg` for in-place problems, `cycle_arg` for linked lists with a cycle, `node_args` for arguments that name tree nodes, and `fresh_output` to reject a "copy" that reuses input nodes.

## Add a real-world exercise

Exercises are defined in `tools/scenariogen/`: a brief, the finished files, tests, and either bugs to put in or unfinished files to start from. The build checks that the finished files pass, that the starting files don't, and that the tests catch every bug on its own:

```bash
python tools/build_scenarios.py
```

Hidden tests are only hidden in the app. Anyone can read them, and the reference solutions in `tools/`, on GitHub.

## Tests

The tests need Python 3.10+. They run the same Python files the browser uses in normal Python. The JavaScript tests need Node 22+ and cover the recommendations and the coach's checks.

```bash
python -m pip install -r requirements.txt
python -m pytest
node --test "tests/js/*.test.mjs"
```

GitHub Actions runs them on Windows, macOS and Linux, and checks that the launchers serve the app on Windows and Linux. The pages, Pyodide and the time limit don't have automated tests yet.

## Roadmap

1. Runtime comparison against reference solutions of different complexities
2. Empirical time-complexity estimate
