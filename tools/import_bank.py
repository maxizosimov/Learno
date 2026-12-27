"""Builds the question bank, data/bank.db, on this computer.

Downloads two public question sets and public company lists, checks every question by running
its reference solution in a sandbox, and keeps the ones that pass. The questions belong to
their owners, so data/ is for personal use and is never committed or published.

Usage: python3 tools/import_bank.py
"""

import json
import os
import sqlite3
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bank import companies, convert, download, drills, verify  # noqa: E402
from effort import effort  # noqa: E402

DATA = Path(__file__).resolve().parent.parent / "data"
SCHEMA = """
CREATE TABLE questions (
    slug TEXT PRIMARY KEY, title TEXT NOT NULL, difficulty TEXT NOT NULL, topic TEXT NOT NULL,
    meta TEXT NOT NULL, description TEXT NOT NULL, starter TEXT NOT NULL, tests TEXT NOT NULL,
    solution TEXT NOT NULL, bug TEXT, effort INTEGER NOT NULL
);
CREATE TABLE companies (name TEXT PRIMARY KEY, segment TEXT NOT NULL);
CREATE TABLE asked (
    slug TEXT NOT NULL, company TEXT NOT NULL REFERENCES companies(name),
    frequency REAL NOT NULL, recent INTEGER NOT NULL, PRIMARY KEY (slug, company)
);
CREATE INDEX asked_by_company ON asked (company);
"""


def write_bank(path, questions, asked):
    """Write to a new file and swap it in, so a failed import leaves the old bank alone."""
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    part.unlink(missing_ok=True)
    db = sqlite3.connect(part)
    dump = lambda value: json.dumps(value, ensure_ascii=False)
    with db:
        db.executescript(SCHEMA)
        db.executemany(
            "INSERT INTO questions VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            [
                (
                    q["slug"], q["meta"]["title"], q["meta"]["difficulty"], q["meta"]["category"], dump(q["meta"]),
                    q["description"], q["starter"], dump(q["tests"]), q["solution"], dump(q["bug"]) if q["bug"] else None,
                    effort(q["solution"]),
                )
                for q in questions
            ],
        )
        names = sorted({company for entry in asked.values() for company in entry["companies"]})
        db.executemany("INSERT INTO companies VALUES (?,?)", [(n, companies.segment(n)) for n in names])
        db.executemany(
            "INSERT INTO asked VALUES (?,?,?,?)",
            [(slug, c, e["frequency"], e["recent"]) for slug, q in asked.items() for c, e in q["companies"].items()],
        )
    db.close()
    os.replace(part, path)


def main():
    command = verify.sandbox_command()
    if not command:
        sys.exit("The import runs downloaded solutions, so it needs a sandbox: macOS, or Linux with bubblewrap (bwrap).")
    rows = download.questions(DATA / "downloads")
    asked = companies.read_lists(download.companies(DATA / "downloads"))

    skipped, ready = Counter(), []
    for row in rows:
        try:
            question = convert.convert(row)
        except convert.Skip as exc:
            skipped[str(exc)] += 1
            continue
        if listed := asked.get(question["slug"]):
            question["meta"]["title"] = listed["title"]
        ready.append(question)

    for row in download.drills(DATA / "downloads").values():
        try:
            ready.append(drills.convert(row))
        except convert.Skip as exc:
            skipped[str(exc)] += 1

    print(f"Checking {len(ready)} questions…", flush=True)
    verdicts = verify.verify(ready, command, DATA / "verdicts.json", lambda done: print(f"  {done} checked", flush=True) if done % 500 == 0 else None)
    kept = []
    for question in ready:
        verdict = verdicts[question["slug"]]
        if verdict["ok"]:
            # Finding a bug in someone else's code comes after the basics.
            basic = question["meta"]["difficulty"] == "Basic"
            kept.append({**question, "bug": None if basic else verdict["bug"]})
        else:
            skipped[verdict["why"]] += 1

    write_bank(DATA / "bank.db", kept, asked)
    levels = Counter(q["meta"]["difficulty"] for q in kept)
    print(f"Saved {len(kept)} questions: " + ", ".join(f"{levels[d]} {d}" for d in ("Basic", "Easy", "Medium", "Hard")))
    print(f"With a company label: {sum(q['slug'] in asked for q in kept)}. Bug hunts: {sum(bool(q['bug']) for q in kept)}.")
    print("Left out: " + ", ".join(f"{n} {why}" for why, n in skipped.most_common()))


if __name__ == "__main__":
    main()
