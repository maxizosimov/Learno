"""Serves Learno on this computer: the web app, the question bank and your progress.

Standard library only. Two databases live in data/, which is never committed:
- bank.db: questions and company lists, built by tools/import_bank.py. Safe to delete and rebuild.
- progress.db: your attempts. Importing questions never touches it.

Usage: python3 server.py [--port 8000] [--open]
"""

import argparse
import json
import re
import sqlite3
import sys
import webbrowser
from contextlib import closing
from functools import partial
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
MAX_BODY = 200_000
ATTEMPT_ID = re.compile(r"[\w-]{1,64}")


class Store:
    """The two databases. Opens a connection per call, so any server thread can use it."""

    def __init__(self, folder):
        folder.mkdir(parents=True, exist_ok=True)
        self.bank_path = folder / "bank.db"
        self.progress_path = folder / "progress.db"
        with closing(sqlite3.connect(self.progress_path)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS attempts (id TEXT PRIMARY KEY, at INTEGER NOT NULL, data TEXT NOT NULL)")

    def bank(self):
        db = sqlite3.connect(f"{self.bank_path.as_uri()}?mode=ro", uri=True)
        db.row_factory = sqlite3.Row
        return closing(db)

    def questions(self):
        """Everything the library lists. Companies are indexes into `companies`, to keep this small."""
        if not self.bank_path.exists():
            return {"questions": [], "companies": []}
        with self.bank() as db:
            companies = [dict(r) for r in db.execute("SELECT name, segment FROM companies ORDER BY name")]
            position = {c["name"]: i for i, c in enumerate(companies)}
            asked = {}
            for row in db.execute("SELECT slug, company, recent FROM asked ORDER BY frequency DESC, company"):
                entry = asked.setdefault(row["slug"], {"companies": [], "recent": []})
                entry["companies"].append(position[row["company"]])
                if row["recent"]:
                    entry["recent"].append(position[row["company"]])
            nobody = {"companies": [], "recent": []}
            questions = []
            for row in db.execute("SELECT slug, title, difficulty, topic, meta, effort, bug IS NOT NULL AS bug FROM questions"):
                questions.append(
                    {
                        "slug": row["slug"], "title": row["title"], "difficulty": row["difficulty"], "category": row["topic"],
                        "tags": json.loads(row["meta"])["tags"], "bug": bool(row["bug"]), "order": row["effort"], **asked.pop(row["slug"], nobody),
                    }
                )
        # What's left are questions the bank doesn't have; the app may know some of them itself.
        return {"questions": questions, "companies": companies, "asked": asked}

    def question(self, slug, bug_hunt=False):
        """One question, without its reference solution. A bug hunt starts from broken code."""
        if not self.bank_path.exists():
            return None
        with self.bank() as db:
            row = db.execute("SELECT * FROM questions WHERE slug = ?", (slug,)).fetchone()
        if row is None or (bug_hunt and not row["bug"]):
            return None
        starter, tests = row["starter"], row["tests"]
        if bug_hunt:
            bug = json.loads(row["bug"])
            starter = bug["code"]
            cases = json.loads(tests)
            cases[bug["failing"][0]].pop("hidden", None)  # Run should show the bug
            tests = json.dumps(cases, ensure_ascii=False)
        # The raw JSON text is passed on: parsing it in JavaScript would change some numbers.
        return {"description": row["description"], "starterCode": starter, "metaText": row["meta"], "testsText": tests}

    def attempts(self):
        with closing(sqlite3.connect(self.progress_path)) as db:
            return [json.loads(data) for (data,) in db.execute("SELECT data FROM attempts ORDER BY at")]

    def save_attempt(self, attempt):
        with closing(sqlite3.connect(self.progress_path)) as db, db:
            db.execute("INSERT OR REPLACE INTO attempts VALUES (?,?,?)", (attempt["id"], attempt["at"], json.dumps(attempt)))


def valid_attempt(value):
    return (
        isinstance(value, dict)
        and isinstance(value.get("id"), str)
        and ATTEMPT_ID.fullmatch(value["id"]) is not None
        and isinstance(value.get("slug"), str)
        and type(value.get("at")) is int
        and 0 <= value["at"] < 2**53
    )


class Handler(SimpleHTTPRequestHandler):
    # Some computers map these to the wrong type, and browsers then refuse to run them.
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "text/javascript", ".mjs": "text/javascript", ".json": "application/json", ".py": "text/plain", ".md": "text/plain",
    }

    def __init__(self, *args, store, **kwargs):
        self.store = store
        super().__init__(*args, directory=str(ROOT / "web"), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, *args):
        pass

    def reply(self, value, status=HTTPStatus.OK):
        body = json.dumps(value, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def local(self):
        """Refuse other websites, including ones whose address was pointed at this computer."""
        port = self.server.server_address[1]
        hosts = {f"localhost:{port}", f"127.0.0.1:{port}"}
        origin = self.headers.get("Origin")
        return self.headers.get("Host") in hosts and (origin is None or origin in {f"http://{h}" for h in hosts})

    def do_GET(self):
        path = unquote(urlsplit(self.path).path)
        if not path.startswith("/api/"):
            return super().do_GET()
        if not self.local():
            return self.reply({"error": "not allowed"}, HTTPStatus.FORBIDDEN)
        found = None
        if path == "/api/status":
            found = {"bank": self.store.bank_path.exists()}
        elif path == "/api/questions":
            found = self.store.questions()
        elif path == "/api/attempts":
            found = self.store.attempts()
        elif match := re.fullmatch(r"/api/(questions|bugs)/([\w-]+)", path):
            found = self.store.question(match[2], bug_hunt=match[1] == "bugs")
        if found is None:
            return self.reply({"error": "not found"}, HTTPStatus.NOT_FOUND)
        self.reply(found)

    def do_POST(self):
        if not self.local() or not self.headers.get("Content-Type", "").startswith("application/json"):
            return self.reply({"error": "not allowed"}, HTTPStatus.FORBIDDEN)
        if urlsplit(self.path).path != "/api/attempts":
            return self.reply({"error": "not found"}, HTTPStatus.NOT_FOUND)
        try:
            length = int(self.headers.get("Content-Length", ""))
            if not 0 <= length <= MAX_BODY:
                raise ValueError("too large")
            attempt = json.loads(self.rfile.read(length))
        except ValueError:
            attempt = None
        if not valid_attempt(attempt):
            return self.reply({"error": "bad attempt"}, HTTPStatus.BAD_REQUEST)
        self.store.save_attempt(attempt)
        self.reply({"ok": True})


def make_server(port, data=ROOT / "data"):
    return ThreadingHTTPServer(("127.0.0.1", port), partial(Handler, store=Store(data)))


def main():
    parser = argparse.ArgumentParser(description="Serve Learno on this computer.")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--open", action="store_true", help="open the browser")
    options = parser.parse_args()
    try:
        server = make_server(options.port)
    except OSError as exc:
        sys.exit(f"Couldn't start on port {options.port}. Is Learno already running? ({exc})")
    url = f"http://localhost:{options.port}"
    print(f"Learno is running at {url} (press Ctrl+C to stop)", flush=True)
    if not (ROOT / "data" / "bank.db").exists():
        print("Only the built-in questions are available. Run “python3 tools/import_bank.py” to add thousands more.", flush=True)
    if options.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
