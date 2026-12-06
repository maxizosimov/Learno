"""Tests for the problem kinds and data types beyond a plain Solution method."""

import json

import harness
from .test_harness import PROBLEM_SLUGS, PROBLEMS, load_problem


def run(code, meta, tests):
    return json.loads(harness.run_json(code, json.dumps(meta), json.dumps(tests), True))


def test_tree_conversion_round_trips_level_order():
    values = [3, 9, 20, None, None, 15, 7]
    assert harness.from_tree(harness.to_tree(values)) == values
    assert harness.from_tree(harness.to_tree([])) == []
    assert harness.from_tree(harness.to_tree([1, None, 2, None, 3])) == [1, None, 2, None, 3]


def test_tree_argument_and_result():
    meta = {"method": "invert", "arg_types": {"root": "TreeNode"}, "return_type": "TreeNode"}
    code = (
        "class Solution:\n"
        "    def invert(self, root):\n"
        "        if root:\n"
        "            root.left, root.right = self.invert(root.right), self.invert(root.left)\n"
        "        return root\n"
    )
    r = run(code, meta, [{"input": {"root": [2, 1, 3]}, "expected": [2, 3, 1]}])
    assert r["status"] == "Accepted"


def test_tree_node_arguments_and_value_result():
    meta = {"method": "pick", "arg_types": {"root": "TreeNode"}, "node_args": {"p": "root"}, "return_type": "TreeNode.val"}
    code = "class Solution:\n    def pick(self, root, p):\n        assert isinstance(p, TreeNode)\n        return p\n"
    r = run(code, meta, [{"input": {"root": [5, 3, 8], "p": 8}, "expected": 8}])
    assert r["status"] == "Accepted"


def test_cycle_argument_links_the_tail():
    meta = {"method": "hasCycle", "arg_types": {"head": "ListNode"}, "cycle_arg": {"list": "head", "pos": "pos"}}
    code = (
        "class Solution:\n"
        "    def hasCycle(self, head):\n"
        "        seen = set()\n"
        "        while head:\n"
        "            if head in seen: return True\n"
        "            seen.add(head); head = head.next\n"
        "        return False\n"
    )
    tests = [
        {"input": {"head": [1, 2, 3], "pos": 0}, "expected": True},
        {"input": {"head": [1, 2, 3], "pos": -1}, "expected": False},
    ]
    assert run(code, meta, tests)["status"] == "Accepted"


def test_in_place_result_reads_the_argument():
    meta = {"method": "clear", "returns_arg": "nums"}
    code = "class Solution:\n    def clear(self, nums):\n        nums[:] = [0] * len(nums)\n"
    assert run(code, meta, [{"input": {"nums": [1, 2]}, "expected": [0, 0]}])["status"] == "Accepted"


def test_design_problem_runs_operations_in_order():
    meta = {"kind": "design", "class": "Counter"}
    code = (
        "class Counter:\n"
        "    def __init__(self, start): self.n = start\n"
        "    def add(self, k): self.n += k\n"
        "    def get(self): return self.n\n"
    )
    case = {"operations": ["Counter", "add", "get", "add", "get"], "arguments": [[5], [2], [], [3], []]}
    r = run(code, meta, [{"input": case, "expected": [None, None, 7, None, 10]}])
    assert r["status"] == "Accepted"


def test_design_problem_needs_the_named_class():
    r = run("class Solution: pass\n", {"kind": "design", "class": "Trie"}, [{"input": {}, "expected": []}])
    assert r["status"] == "Compile Error"
    assert "Trie" in r["message"]


def test_roundtrip_requires_a_string():
    meta = {"kind": "roundtrip", "class": "Codec", "methods": ["encode", "decode"]}
    good = "class Codec:\n    def encode(self, xs): return repr(xs)\n    def decode(self, s): return eval(s)\n"
    cheat = "class Codec:\n    def encode(self, xs): return xs\n    def decode(self, s): return s\n"
    tests = [{"input": {"strs": ["a", ""]}, "expected": ["a", ""]}]
    assert run(good, meta, tests)["status"] == "Accepted"
    r = run(cheat, meta, tests)
    assert r["status"] == "Runtime Error"
    assert "must return a string" in r["cases"][0]["error"]


def test_unordered_nested_ignores_both_orders():
    meta = {"method": "f", "compare": "unordered_nested"}
    code = "class Solution:\n    def f(self):\n        return [['b', 'a'], ['c']]\n"
    assert run(code, meta, [{"input": {}, "expected": [["c"], ["a", "b"]]}])["status"] == "Accepted"


def test_checker_accepts_any_valid_answer():
    checker = "def check(inp, out, expected):\n    return out in inp['options']\n"
    meta = {"method": "f", "compare": "checker", "checker": checker}
    tests = [{"input": {"options": ["x", "y"]}, "expected": "x"}]
    assert run("class Solution:\n    def f(self, options): return 'y'\n", meta, tests)["status"] == "Accepted"
    assert run("class Solution:\n    def f(self, options): return 'z'\n", meta, tests)["status"] == "Wrong Answer"


def test_graph_clone_must_not_reuse_nodes():
    meta = {"method": "clone", "arg_types": {"node": "Node"}, "return_type": "Node", "fresh_output": "node"}
    tests = [{"input": {"node": [[2], [1]]}, "expected": [[2], [1]]}]
    lazy = "class Solution:\n    def clone(self, node): return node\n"
    r = run(lazy, meta, tests)
    assert r["status"] == "Runtime Error"
    assert "copy" in r["cases"][0]["error"]


def test_long_lists_are_freed_without_deep_recursion():
    # Pyodide's stack can't free a long chain recursively; the harness unlinks it first.
    head = harness.to_list_node(range(10000))
    harness.unlink(head)
    assert head.next is None


def test_every_problem_has_a_known_topic():
    known = {
        "Arrays & Hashing", "Two Pointers", "Sliding Window", "Stack", "Binary Search", "Linked List", "Trees",
        "Tries", "Heap", "Backtracking", "Graphs", "1-D Dynamic Programming", "2-D Dynamic Programming",
        "Greedy", "Intervals", "Math & Geometry", "Bit Manipulation",
    }
    for slug in PROBLEM_SLUGS:
        assert load_problem(slug, PROBLEMS).meta.get("category") in known, slug
