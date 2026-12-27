"""Downloads the question set and the company lists into data/downloads/. Nothing here is run as code."""

import gzip
import json
import time
import urllib.error
import urllib.request

ROWS = (
    "https://datasets-server.huggingface.co/rows?dataset={dataset}"
    "&config={config}&split={split}&offset={offset}&length={length}"
)
COMPANIES = "https://codeload.github.com/liquidslr/leetcode-company-wise-problems/zip/HEAD"
PAGE = 100
TRIES = 6


def fetch(url):
    request = urllib.request.Request(url, headers={"Accept-Encoding": "gzip", "User-Agent": "question-importer"})
    for attempt in range(TRIES):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                body = response.read()
                return gzip.decompress(body) if response.headers.get("Content-Encoding") == "gzip" else body
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
            retry = not isinstance(exc, urllib.error.HTTPError) or exc.code == 429 or exc.code >= 500
            if not retry or attempt == TRIES - 1:
                raise
            time.sleep(5 * 2**attempt)


def write_atomically(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    part.write_bytes(data)
    part.replace(path)


def pages(folder, name, dataset, config, split):
    """Every row of one split, downloading the pages that aren't there yet."""
    rows, offset, total = [], 0, 1
    while offset < total:
        path = folder / f"{name}-{split}-{offset:05}.json.gz"
        if not path.exists():
            print(f"Downloading {name} ({split}) from {offset}…", flush=True)
            body = fetch(ROWS.format(dataset=dataset, config=config, split=split, offset=offset, length=PAGE))
            write_atomically(path, gzip.compress(body))
        page = json.loads(gzip.decompress(path.read_bytes()))
        total = page["num_rows_total"]
        rows += [r["row"] for r in page["rows"] if not r["truncated_cells"]]
        offset += PAGE
    return rows


def questions(folder):
    return [row for split in ("train", "test") for row in pages(folder, "questions", "newfacade/LeetCodeDataset", "default", split)]


def drills(folder):
    """MBPP: {id: row}. Where people cleaned a problem up, their wording and tests win."""
    rows = {}
    for config in ("full", "sanitized"):
        for split in ("train", "test", "validation", "prompt"):
            for row in pages(folder, f"mbpp-{config}", "google-research-datasets/mbpp", config, split):
                rows[row["task_id"]] = {
                    "id": row["task_id"], "text": row.get("text") or row["prompt"], "code": row["code"],
                    "tests": row["test_list"], "clean": config == "sanitized",
                }
    return rows


def companies(folder):
    """Path of the zip with one folder of CSV files per company."""
    path = folder / "companies.zip"
    if not path.exists():
        print("Downloading company lists…", flush=True)
        write_atomically(path, fetch(COMPANIES))
    return path
