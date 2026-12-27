import http.client
import json
import sys
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
import import_bank  # noqa: E402
import server  # noqa: E402

QUESTION = {
    "slug": "add-up",
    "meta": {"title": "Add Up", "difficulty": "Easy", "category": "Math & Geometry", "tags": ["Math"], "method": "add"},
    "description": "Add.", "starter": "starter", "solution": "SECRET",
    "tests": [{"input": {"a": 1.0}, "expected": 1.0}, {"input": {"a": 2**60}, "expected": 3, "hidden": True}],
    "bug": {"code": "broken", "failing": [1]},
}
ASKED = {
    "add-up": {"title": "Add Up", "companies": {"Google": {"frequency": 9.0, "recent": True}, "Notion": {"frequency": 1.0, "recent": False}}},
    "elsewhere": {"title": "Elsewhere", "companies": {"Google": {"frequency": 1.0, "recent": False}}},
}
ATTEMPT = {"id": "a-1", "slug": "add-up", "at": 1700000000000, "solved": False}


@pytest.fixture
def ask(tmp_path):
    import_bank.write_bank(tmp_path / "bank.db", [QUESTION], ASKED)
    app = server.make_server(0, tmp_path)
    port = app.server_address[1]
    threading.Thread(target=app.serve_forever, args=(0.01,), daemon=True).start()

    def request(method, path, body=None, headers=None, raw=False):
        connection = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        send = {"Host": f"localhost:{port}", "Content-Type": "application/json", **(headers or {})}
        connection.request(method, path, body if body is None or isinstance(body, bytes) else json.dumps(body), send)
        response = connection.getresponse()
        data = response.read()
        connection.close()
        return response.status, data if raw else json.loads(data)

    request.folder = tmp_path
    yield request
    app.shutdown()
    app.server_close()


def test_lists_questions_with_companies(ask):
    status, found = ask("GET", "/api/questions")
    assert status == 200
    (question,) = found["questions"]
    assert [found["companies"][i]["name"] for i in question["companies"]] == ["Google", "Notion"]
    assert [found["companies"][i]["name"] for i in question["recent"]] == ["Google"]
    assert list(found["asked"]) == ["elsewhere"]


def test_the_reference_solution_never_leaves_the_server(ask):
    for path in ("/api/questions", "/api/questions/add-up", "/api/bugs/add-up"):
        assert b"SECRET" not in ask("GET", path, raw=True)[1]


def test_numbers_are_passed_on_exactly(ask):
    tests = ask("GET", "/api/questions/add-up")[1]["testsText"]
    assert "1.0" in tests and str(2**60) in tests


def test_bug_hunt_starts_broken_and_shows_a_failing_test(ask):
    found = ask("GET", "/api/bugs/add-up")[1]
    assert found["starterCode"] == "broken"
    assert not any(t.get("hidden") for t in json.loads(found["testsText"]))


def test_attempts_are_saved_and_updated(ask):
    assert ask("GET", "/api/attempts")[1] == []
    ask("POST", "/api/attempts", ATTEMPT)
    ask("POST", "/api/attempts", {**ATTEMPT, "solved": True})
    assert ask("GET", "/api/attempts")[1] == [{**ATTEMPT, "solved": True}]


def test_reimporting_questions_keeps_progress(ask):
    ask("POST", "/api/attempts", ATTEMPT)
    import_bank.write_bank(ask.folder / "bank.db", [], {})
    assert len(ask("GET", "/api/attempts")[1]) == 1
    assert ask("GET", "/api/questions")[1]["questions"] == []


@pytest.mark.parametrize("headers", [{"Origin": "https://evil.example"}, {"Host": "evil.example"}, {"Content-Type": "text/plain"}])
def test_other_websites_cannot_write(ask, headers):
    assert ask("POST", "/api/attempts", ATTEMPT, headers)[0] == 403
    assert ask("GET", "/api/attempts")[1] == []


def test_other_websites_cannot_read(ask):
    assert ask("GET", "/api/attempts", headers={"Host": "evil.example"})[0] == 403


@pytest.mark.parametrize("body", [b"", b"nonsense", b"[]", {"id": "x"}, {**ATTEMPT, "id": "../x"}, {**ATTEMPT, "at": 1.5}, {**ATTEMPT, "at": True}])
def test_bad_attempts_are_refused(ask, body):
    assert ask("POST", "/api/attempts", body)[0] == 400


def test_unknown_questions_and_private_files(ask):
    assert ask("GET", "/api/questions/nope")[0] == 404
    assert ask("GET", "/../data/bank.db", raw=True)[0] == 404
    assert ask("GET", "/%2e%2e/server.py", raw=True)[0] == 404


def test_works_without_a_bank(ask):
    (ask.folder / "bank.db").unlink()
    assert ask("GET", "/api/status")[1] == {"bank": False}
    assert ask("GET", "/api/questions")[1]["questions"] == []
