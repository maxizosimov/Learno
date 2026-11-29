from fastapi.testclient import TestClient

import learno.main as main

client = TestClient(main.app)


def test_list_and_get_problem():
    slugs = [p["slug"] for p in client.get("/api/problems").json()]
    assert "two_sum" in slugs
    p = client.get("/api/problems/two_sum").json()
    assert p["title"] == "Two Sum"
    assert all(not e.get("hidden") for e in p["examples"])


def test_unknown_problem_404():
    assert client.get("/api/problems/nope").status_code == 404


def test_run_and_submit(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DATA_DIR", tmp_path)
    brute = (
        "class Solution:\n"
        "    def twoSum(self, nums, target):\n"
        "        for i in range(len(nums)):\n"
        "            for j in range(i + 1, len(nums)):\n"
        "                if nums[i] + nums[j] == target:\n"
        "                    return [j, i]\n"  # reversed order: compare is unordered
    )
    run = client.post("/api/problems/two_sum/run", json={"code": brute}).json()
    assert run["status"] == "Accepted" and run["total"] == 3

    sub = client.post("/api/problems/two_sum/submit", json={"code": brute}).json()
    assert sub["status"] == "Accepted" and sub["total"] > 3
    assert (tmp_path / "submissions.jsonl").exists()


def test_index_served():
    r = client.get("/")
    assert r.status_code == 200 and "Learno" in r.text
