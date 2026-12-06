from .core import problem, rng
import string


def word(r, n, letters=string.ascii_lowercase):
    return "".join(r.choice(letters) for _ in range(n))


def design_ops(r, n, make_op, cls):
    ops, args = [cls], [[]]
    for _ in range(n):
        op, a = make_op(r)
        ops.append(op)
        args.append(a)
    return {"operations": ops, "arguments": args}


# ---------------- Tries ----------------
r = rng(201)
trie_words = [word(r, r.randint(1, 6), "abcd") for _ in range(300)]
def trie_op(r):
    kind = r.random()
    w = r.choice(trie_words)
    if kind < 0.4:
        return "insert", [w]
    if kind < 0.7:
        return "search", [w if r.random() < 0.5 else word(r, r.randint(1, 6), "abcd")]
    return "startsWith", [w[: r.randint(1, len(w))]]
problem(
    "implement_trie", "Implement Trie (Prefix Tree)", "Medium", "Tries", ["trie", "design"],
    """
    class Trie:
        def __init__(self):
            pass

        def insert(self, word: str) -> None:
            pass

        def search(self, word: str) -> bool:
            pass

        def startsWith(self, prefix: str) -> bool:
            pass
    """,
    """
    A **trie** (prefix tree) stores strings so you can look up whole words and prefixes quickly. Implement the `Trie` class:

    - `Trie()` creates an empty trie.
    - `insert(word)` adds `word`.
    - `search(word)` returns `true` if `word` was inserted before, else `false`.
    - `startsWith(prefix)` returns `true` if any inserted word starts with `prefix`, else `false`.

    Each test is a list of operations and their arguments; the expected output lists every call's return value (`null` for the constructor and `insert`).
    """,
    """
    class Trie:
        def __init__(self):
            self.root = {}

        def insert(self, word):
            node = self.root
            for c in word:
                node = node.setdefault(c, {})
            node["$"] = True

        def _find(self, s):
            node = self.root
            for c in s:
                if c not in node:
                    return None
                node = node[c]
            return node

        def search(self, word):
            node = self._find(word)
            return bool(node and "$" in node)

        def startsWith(self, prefix):
            return self._find(prefix) is not None
    """,
    [{"operations": ["Trie", "insert", "search", "search", "startsWith", "insert", "search"],
      "arguments": [[], ["plane"], ["plane"], ["plan"], ["plan"], ["plan"], ["plan"]]},
     {"operations": ["Trie", "search", "startsWith"], "arguments": [[], ["a"], ["a"]]}],
    [{"operations": ["Trie", "insert", "startsWith", "search"], "arguments": [[], ["ab"], ["ab"], ["a"]]},
     design_ops(r, 3000, trie_op, "Trie")],
    ["`1 <= word.length, prefix.length <= 2000`", "Words contain only lowercase English letters.",
     "At most `3 * 10^4` calls in total."],
    kind="design", **{"class": "Trie"},
)

r = rng(202)
dict_words = [word(r, r.randint(1, 5), "abc") for _ in range(200)]
def dict_op(r):
    if r.random() < 0.45:
        return "addWord", [r.choice(dict_words)]
    w = list(r.choice(dict_words) if r.random() < 0.6 else word(r, r.randint(1, 5), "abc"))
    for i in range(len(w)):
        if r.random() < 0.3:
            w[i] = "."
    return "search", ["".join(w)]
problem(
    "design_add_and_search_words", "Design Add and Search Words Data Structure", "Medium", "Tries", ["trie", "design", "dfs"],
    """
    class WordDictionary:
        def __init__(self):
            pass

        def addWord(self, word: str) -> None:
            pass

        def search(self, word: str) -> bool:
            pass
    """,
    """
    Build a `WordDictionary` that stores words and finds them with simple patterns:

    - `WordDictionary()` creates an empty dictionary.
    - `addWord(word)` stores `word`.
    - `search(word)` returns `true` if a stored word matches `word`. In `word`, a dot `.` matches any single letter.

    Each test is a list of operations and their arguments; the expected output lists every call's return value.
    """,
    """
    class WordDictionary:
        def __init__(self):
            self.root = {}

        def addWord(self, word):
            node = self.root
            for c in word:
                node = node.setdefault(c, {})
            node["$"] = True

        def search(self, word):
            def dfs(node, i):
                if i == len(word):
                    return "$" in node
                c = word[i]
                if c == ".":
                    return any(dfs(child, i + 1) for key, child in node.items() if key != "$")
                return c in node and dfs(node[c], i + 1)
            return dfs(self.root, 0)
    """,
    [{"operations": ["WordDictionary", "addWord", "addWord", "addWord", "search", "search", "search", "search"],
      "arguments": [[], ["bad"], ["dad"], ["mad"], ["pad"], ["bad"], [".ad"], ["b.."]]},
     {"operations": ["WordDictionary", "search"], "arguments": [[], ["."]]}],
    [{"operations": ["WordDictionary", "addWord", "search", "search"], "arguments": [[], ["a"], ["."], [".."]]},
     design_ops(r, 2000, dict_op, "WordDictionary")],
    ["`1 <= word.length <= 25`", "`word` in `addWord` has lowercase letters; in `search` it may also have dots.",
     "At most `10^4` calls in total."],
    kind="design", **{"class": "WordDictionary"},
)

r = rng(203)
def board(r, rows, cols, letters):
    return [[r.choice(letters) for _ in range(cols)] for _ in range(rows)]
def path_word(r, b, n):
    rows, cols = len(b), len(b[0])
    i, j = r.randrange(rows), r.randrange(cols)
    seen, out = {(i, j)}, [b[i][j]]
    for _ in range(n - 1):
        moves = [(i + di, j + dj) for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1))
                 if 0 <= i + di < rows and 0 <= j + dj < cols and (i + di, j + dj) not in seen]
        if not moves:
            break
        i, j = r.choice(moves)
        seen.add((i, j))
        out.append(b[i][j])
    return "".join(out)
big_board = board(r, 12, 12, "abcdef")
ws_words = list({path_word(r, big_board, r.randint(2, 9)) for _ in range(150)} | {word(r, r.randint(3, 8), "abcdef") for _ in range(150)})
problem(
    "word_search_ii", "Word Search II", "Hard", "Tries", ["trie", "backtracking", "matrix"],
    """
    class Solution:
        def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
            pass
    """,
    """
    You're given a grid of letters `board` and a list of distinct strings `words`. Return every word from `words` that can be spelled on the board.

    A word is spelled by moving between **horizontally or vertically** neighboring cells, one letter at a time, and the same cell can't be used twice in one word.
    """,
    """
    class Solution:
        def findWords(self, board, words):
            root = {}
            for w in words:
                node = root
                for c in w:
                    node = node.setdefault(c, {})
                node["$"] = w
            rows, cols, found = len(board), len(board[0]), []
            def dfs(i, j, parent):
                c = board[i][j]
                node = parent.get(c)
                if node is None:
                    return
                if "$" in node:
                    found.append(node.pop("$"))
                board[i][j] = "#"
                for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                    if 0 <= x < rows and 0 <= y < cols and board[x][y] != "#":
                        dfs(x, y, node)
                board[i][j] = c
                if not node:
                    parent.pop(c)
            for i in range(rows):
                for j in range(cols):
                    dfs(i, j, root)
            return found
    """,
    [{"board": [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]],
      "words": ["oath", "pea", "eat", "rain"]},
     {"board": [["a", "b"], ["c", "d"]], "words": ["abcb"]}],
    [{"board": [["a"]], "words": ["a", "aa"]}, {"board": [["a", "b"], ["c", "d"]], "words": ["abdc", "acdb", "ad"]},
     {"board": big_board, "words": ws_words}],
    ["`1 <= rows, cols <= 12`", "`1 <= words.length <= 3 * 10^4`", "`1 <= words[i].length <= 10`",
     "Letters are lowercase English; `words` are distinct."],
    method="findWords", compare="unordered",
)

# ---------------- Heap ----------------
r = rng(204)
def median_op(r):
    if r.random() < 0.6:
        return "addNum", [r.randint(-10**5, 10**5)]
    return "findMedian", []
def median_case(r, n):
    case = design_ops(r, n, median_op, "MedianFinder")
    case["operations"].insert(1, "addNum")  # findMedian is only called on a non-empty stream
    case["arguments"].insert(1, [r.randint(-10**5, 10**5)])
    return case
problem(
    "find_median_from_data_stream", "Find Median from Data Stream", "Hard", "Heap", ["heap", "design"],
    """
    class MedianFinder:
        def __init__(self):
            pass

        def addNum(self, num: int) -> None:
            pass

        def findMedian(self) -> float:
            pass
    """,
    """
    The **median** of a list of numbers is the middle value once they're sorted. With an even count, it's the average of the two middle values (the median of `[2, 3]` is `2.5`).

    Implement `MedianFinder`:

    - `MedianFinder()` starts with no numbers.
    - `addNum(num)` adds an integer.
    - `findMedian()` returns the median of all numbers added so far. It's only called after at least one number was added.

    Each test is a list of operations and their arguments; the expected output lists every call's return value.
    """,
    """
    import heapq
    class MedianFinder:
        def __init__(self):
            self.low = []   # max-heap (negated) of the smaller half
            self.high = []  # min-heap of the larger half

        def addNum(self, num):
            heapq.heappush(self.low, -num)
            heapq.heappush(self.high, -heapq.heappop(self.low))
            if len(self.high) > len(self.low):
                heapq.heappush(self.low, -heapq.heappop(self.high))

        def findMedian(self):
            if len(self.low) > len(self.high):
                return float(-self.low[0])
            return (-self.low[0] + self.high[0]) / 2
    """,
    [{"operations": ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"],
      "arguments": [[], [1], [2], [], [3], []]},
     {"operations": ["MedianFinder", "addNum", "findMedian"], "arguments": [[], [-7], []]}],
    [{"operations": ["MedianFinder", "addNum", "addNum", "findMedian"], "arguments": [[], [5], [5], []]},
     median_case(r, 200), median_case(r, 20000)],
    ["`-10^5 <= num <= 10^5`", "At most `5 * 10^4` calls in total."],
    followup="if every number were between 0 and 100, how could you make it faster?",
    kind="design", **{"class": "MedianFinder"},
)

# ---------------- Backtracking ----------------
problem(
    "combination_sum", "Combination Sum", "Medium", "Backtracking", ["backtracking", "arrays"],
    """
    class Solution:
        def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
            pass
    """,
    """
    You're given an array of **distinct** positive integers `candidates` and a positive integer `target`. Return every unique combination of candidates that adds up to `target`.

    You may use the same candidate **any number of times**. Two combinations are the same if they use each number the same number of times, so `[2,2,3]` and `[3,2,2]` count once.
    """,
    """
    class Solution:
        def combinationSum(self, candidates, target):
            nums = sorted(candidates)
            out, path = [], []
            def go(start, remaining):
                if remaining == 0:
                    out.append(path[:])
                    return
                for i in range(start, len(nums)):
                    if nums[i] > remaining:
                        break
                    path.append(nums[i])
                    go(i, remaining - nums[i])
                    path.pop()
            go(0, target)
            return out
    """,
    [{"candidates": [2, 3, 6, 7], "target": 7}, {"candidates": [2, 3, 5], "target": 8}, {"candidates": [2], "target": 1}],
    [{"candidates": [1], "target": 3}, {"candidates": [7, 3, 2], "target": 18},
     {"candidates": [2, 3, 5, 7, 11, 13], "target": 40}, {"candidates": [4, 9, 15, 21, 30], "target": 39}],
    ["`1 <= candidates.length <= 30`", "`2 <= candidates[i] <= 40`, all distinct", "`1 <= target <= 40`"],
    method="combinationSum", compare="unordered_nested",
)

r = rng(205)
ws_board = board(r, 6, 6, "abc")
problem(
    "word_search", "Word Search", "Medium", "Backtracking", ["backtracking", "matrix"],
    """
    class Solution:
        def exist(self, board: List[List[str]], word: str) -> bool:
            pass
    """,
    """
    Given a grid of letters `board` and a string `word`, return `true` if `word` can be spelled on the grid.

    You spell a word by moving between **horizontally or vertically** neighboring cells, one letter at a time. A cell can't be used twice in the same word.
    """,
    """
    class Solution:
        def exist(self, board, word):
            rows, cols = len(board), len(board[0])
            def dfs(i, j, k):
                if k == len(word):
                    return True
                if not (0 <= i < rows and 0 <= j < cols) or board[i][j] != word[k]:
                    return False
                board[i][j] = "#"
                found = any(dfs(x, y, k + 1) for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)))
                board[i][j] = word[k]
                return found
            return any(dfs(i, j, 0) for i in range(rows) for j in range(cols))
    """,
    [{"board": [["c", "a", "t", "s"], ["o", "x", "e", "n"], ["d", "o", "g", "e"]], "word": "cats"},
     {"board": [["c", "a", "t", "s"], ["o", "x", "e", "n"], ["d", "o", "g", "e"]], "word": "dogen"},
     {"board": [["c", "a", "t", "s"], ["o", "x", "e", "n"], ["d", "o", "g", "e"]], "word": "catt"}],
    [{"board": [["a"]], "word": "a"}, {"board": [["a", "a"]], "word": "aaa"},
     {"board": ws_board, "word": path_word(r, ws_board, 12)},
     {"board": [["a"] * 5 for _ in range(5)], "word": "a" * 11 + "b"}],
    ["`1 <= rows, cols <= 6`", "`1 <= word.length <= 15`", "Letters are English, upper or lower case."],
    followup="how would you prune the search to make it faster on boards like the last test?",
    method="exist",
)

# ---------------- Graphs ----------------
r = rng(206)
def island_grid(r, rows, cols, p):
    return [["1" if r.random() < p else "0" for _ in range(cols)] for _ in range(rows)]
problem(
    "number_of_islands", "Number of Islands", "Medium", "Graphs", ["graphs", "dfs", "bfs", "matrix"],
    """
    class Solution:
        def numIslands(self, grid: List[List[str]]) -> int:
            pass
    """,
    """
    You're given a map `grid` where `"1"` is land and `"0"` is water. An **island** is a group of land cells connected horizontally or vertically (not diagonally). Everything outside the grid is water.

    Return the number of islands.
    """,
    """
    class Solution:
        def numIslands(self, grid):
            rows, cols = len(grid), len(grid[0])
            seen, count = set(), 0
            for i in range(rows):
                for j in range(cols):
                    if grid[i][j] == "1" and (i, j) not in seen:
                        count += 1
                        stack = [(i, j)]
                        seen.add((i, j))
                        while stack:
                            x, y = stack.pop()
                            for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                                if 0 <= a < rows and 0 <= b < cols and grid[a][b] == "1" and (a, b) not in seen:
                                    seen.add((a, b))
                                    stack.append((a, b))
            return count
    """,
    [{"grid": [["1", "1", "0", "0"], ["1", "0", "0", "1"], ["0", "0", "1", "1"], ["0", "0", "0", "0"]]},
     {"grid": [["1", "1", "1"], ["0", "1", "0"], ["1", "1", "1"]]}, {"grid": [["0"]]}],
    [{"grid": [["1"]]}, {"grid": [["1", "0", "1", "0", "1"]]}, {"grid": island_grid(r, 100, 100, 0.4)},
     {"grid": island_grid(r, 150, 150, 0.6)}],
    ["`1 <= rows, cols <= 300`", "Each cell is `\"0\"` or `\"1\"`."],
    method="numIslands",
)

r = rng(207)
def random_graph(r, n, extra):
    edges = set()
    for v in range(2, n + 1):
        edges.add((r.randint(1, v - 1), v))
    for _ in range(extra):
        a, b = r.sample(range(1, n + 1), 2)
        edges.add((min(a, b), max(a, b)))
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a - 1].append(b)
        adj[b - 1].append(a)
    return [sorted(x) for x in adj]
problem(
    "clone_graph", "Clone Graph", "Medium", "Graphs", ["graphs", "dfs", "bfs", "hash map"],
    """
    # Definition for a graph node (already provided, no import needed):
    # class Node:
    #     def __init__(self, val=0, neighbors=None):
    #         self.val = val
    #         self.neighbors = neighbors if neighbors is not None else []
    class Solution:
        def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
            pass
    """,
    """
    You're given one node of a connected, undirected graph. Return a **deep copy** of the whole graph: brand-new `Node` objects with the same values and the same connections. Don't reuse any node from the input.

    ```python
    class Node:
        def __init__(self, val=0, neighbors=None):
            self.val = val
            self.neighbors = neighbors if neighbors is not None else []
    ```

    Nodes are numbered `1` to `n` and node `i` has value `i`. The examples show the graph as an adjacency list: the list at index `i - 1` holds the neighbors of node `i`. Your function receives node `1` (or `None` for an empty graph) and should return the copy of node `1`.
    """,
    """
    class Solution:
        def cloneGraph(self, node):
            if node is None:
                return None
            copies = {node: Node(node.val)}
            stack = [node]
            while stack:
                cur = stack.pop()
                for nb in cur.neighbors:
                    if nb not in copies:
                        copies[nb] = Node(nb.val)
                        stack.append(nb)
                    copies[cur].neighbors.append(copies[nb])
            return copies[node]
    """,
    [{"node": [[2, 4], [1, 3], [2, 4], [1, 3]]}, {"node": [[]]}, {"node": []}],
    [{"node": [[2], [1]]}, {"node": random_graph(r, 30, 20)}, {"node": random_graph(r, 100, 200)}],
    ["The graph has `0` to `100` nodes, with values `1` to `n`.", "No repeated edges or self-loops; the graph is connected."],
    method="cloneGraph", arg_types={"node": "Node"}, return_type="Node", fresh_output="node",
)

r = rng(208)
def heights(r, rows, cols, hi):
    return [[r.randint(0, hi) for _ in range(cols)] for _ in range(rows)]
problem(
    "pacific_atlantic_water_flow", "Pacific Atlantic Water Flow", "Medium", "Graphs", ["graphs", "dfs", "bfs", "matrix"],
    """
    class Solution:
        def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
            pass
    """,
    """
    An island is a grid of cells, `heights[r][c]` being the height of each. The **Pacific** ocean touches the island's top and left edges; the **Atlantic** touches its bottom and right edges.

    Rain water flows from a cell to a horizontal or vertical neighbor whose height is **less than or equal** to its own, and from any edge cell into the ocean beside it.

    Return the coordinates `[r, c]` of every cell from which water can reach **both** oceans.
    """,
    """
    class Solution:
        def pacificAtlantic(self, heights):
            rows, cols = len(heights), len(heights[0])
            def reach(starts):
                seen = set(starts)
                stack = list(starts)
                while stack:
                    x, y = stack.pop()
                    for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= a < rows and 0 <= b < cols and (a, b) not in seen and heights[a][b] >= heights[x][y]:
                            seen.add((a, b))
                            stack.append((a, b))
                return seen
            pacific = reach([(0, j) for j in range(cols)] + [(i, 0) for i in range(rows)])
            atlantic = reach([(rows - 1, j) for j in range(cols)] + [(i, cols - 1) for i in range(rows)])
            return [list(p) for p in sorted(pacific & atlantic)]
    """,
    [{"heights": [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]},
     {"heights": [[7]]}, {"heights": [[3, 3], [3, 3]]}],
    [{"heights": [[1, 2, 3], [8, 9, 4], [7, 6, 5]]}, {"heights": heights(r, 40, 40, 20)},
     {"heights": heights(r, 120, 120, 10**5)}],
    ["`1 <= rows, cols <= 200`", "`0 <= heights[r][c] <= 10^5`"],
    method="pacificAtlantic", compare="unordered",
)

r = rng(209)
def dag(r, n, m, cycle):
    order = list(range(n))
    r.shuffle(order)
    edges = set()
    while len(edges) < m:
        a, b = sorted(r.sample(range(n), 2))
        edges.add((order[b], order[a]))  # take order[a] before order[b]
    edges = [list(e) for e in edges]
    if cycle:  # [a, b] plus [b, a]: each course needs the other first
        a, b = edges[0]
        edges.append([b, a])
    return {"numCourses": n, "prerequisites": edges}
problem(
    "course_schedule", "Course Schedule", "Medium", "Graphs", ["graphs", "topological sort", "cycle detection"],
    """
    class Solution:
        def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
            pass
    """,
    """
    There are `numCourses` courses numbered `0` to `numCourses - 1`. Each pair `[a, b]` in `prerequisites` means you must take course `b` before course `a`.

    Return `true` if it's possible to take every course, or `false` if the requirements make it impossible.
    """,
    """
    from collections import deque
    class Solution:
        def canFinish(self, numCourses, prerequisites):
            after = [[] for _ in range(numCourses)]
            waiting = [0] * numCourses
            for a, b in prerequisites:
                after[b].append(a)
                waiting[a] += 1
            ready = deque(i for i in range(numCourses) if waiting[i] == 0)
            done = 0
            while ready:
                c = ready.popleft()
                done += 1
                for nxt in after[c]:
                    waiting[nxt] -= 1
                    if waiting[nxt] == 0:
                        ready.append(nxt)
            return done == numCourses
    """,
    [{"numCourses": 2, "prerequisites": [[1, 0]]}, {"numCourses": 2, "prerequisites": [[1, 0], [0, 1]]},
     {"numCourses": 4, "prerequisites": [[1, 0], [2, 1], [3, 2], [1, 3]]}],
    [{"numCourses": 1, "prerequisites": []}, {"numCourses": 3, "prerequisites": [[0, 0]]},
     dag(r, 2000, 5000, False), dag(r, 2000, 5000, True)],
    ["`1 <= numCourses <= 2000`", "`0 <= prerequisites.length <= 5000`", "All pairs are distinct."],
    method="canFinish",
)

r = rng(210)
def forest(r, n, components, extra):
    nodes = list(range(n))
    r.shuffle(nodes)
    groups = [nodes[i::components] for i in range(components)]
    edges = set()
    for g in groups:
        for i in range(1, len(g)):
            a, b = g[r.randrange(i)], g[i]
            edges.add((min(a, b), max(a, b)))
        for _ in range(extra if len(g) > 2 else 0):
            a, b = r.sample(g, 2)
            edges.add((min(a, b), max(a, b)))
    edges = [list(e) for e in edges]
    r.shuffle(edges)
    return {"n": n, "edges": edges}
problem(
    "number_of_connected_components", "Number of Connected Components in an Undirected Graph", "Medium", "Graphs",
    ["graphs", "union find", "dfs"],
    """
    class Solution:
        def countComponents(self, n: int, edges: List[List[int]]) -> int:
            pass
    """,
    """
    A graph has `n` nodes labeled `0` to `n - 1`. Each `[a, b]` in `edges` is an undirected edge between nodes `a` and `b`.

    Return the number of **connected components**: groups of nodes that can reach each other, with no path to any other group.
    """,
    """
    class Solution:
        def countComponents(self, n, edges):
            parent = list(range(n))
            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x
            count = n
            for a, b in edges:
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb
                    count -= 1
            return count
    """,
    [{"n": 5, "edges": [[0, 1], [1, 2], [3, 4]]}, {"n": 5, "edges": [[0, 1], [1, 2], [2, 3], [3, 4]]},
     {"n": 3, "edges": []}],
    [{"n": 1, "edges": []}, forest(r, 2000, 37, 5), forest(r, 5000, 1, 100), forest(r, 5000, 900, 0)],
    ["`1 <= n <= 5000`", "No repeated edges or self-loops."],
    method="countComponents",
)

r = rng(211)
def tree_edges(r, n):
    return forest(r, n, 1, 0)
def with_extra_edge(r, n):
    case = forest(r, n, 1, 0)
    existing = {tuple(e) for e in case["edges"]}
    while True:
        a, b = sorted(r.sample(range(n), 2))
        if (a, b) not in existing:
            case["edges"].append([a, b])
            return case
def drop_edge(r, n):
    case = forest(r, n, 1, 0)
    case["edges"].pop()  # n - 2 edges: no cycle, but not connected
    return case
problem(
    "graph_valid_tree", "Graph Valid Tree", "Medium", "Graphs", ["graphs", "union find", "dfs"],
    """
    class Solution:
        def validTree(self, n: int, edges: List[List[int]]) -> bool:
            pass
    """,
    """
    You have `n` nodes labeled `0` to `n - 1` and a list of undirected `edges`.

    Return `true` if these edges form a valid **tree**: every node is connected, and there are no cycles.
    """,
    """
    class Solution:
        def validTree(self, n, edges):
            if len(edges) != n - 1:
                return False
            parent = list(range(n))
            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x
            for a, b in edges:
                ra, rb = find(a), find(b)
                if ra == rb:
                    return False
                parent[ra] = rb
            return True
    """,
    [{"n": 5, "edges": [[0, 1], [0, 2], [0, 3], [1, 4]]}, {"n": 5, "edges": [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]},
     {"n": 4, "edges": [[0, 1], [2, 3]]}],
    [{"n": 1, "edges": []}, {"n": 2, "edges": []}, {"n": 4, "edges": [[0, 1], [1, 2], [2, 0]]},
     tree_edges(r, 2000), with_extra_edge(r, 2000), drop_edge(r, 2000)],
    ["`1 <= n <= 2000`", "No repeated edges or self-loops."],
    method="validTree",
)

r = rng(212)
ALIEN_CHECK = '''
def check(inp, out, expected):
    words = inp["words"]
    if expected == "":
        return out == ""
    letters = set("".join(words))
    if not isinstance(out, str) or len(out) != len(letters) or set(out) != letters:
        return False
    rank = {c: i for i, c in enumerate(out)}
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y:
                if rank[x] > rank[y]:
                    return False
                break
    return True
'''
def alien_words(r, alphabet, n, length):
    rank = {c: i for i, c in enumerate(alphabet)}
    words = sorted({word(r, r.randint(1, length), alphabet) for _ in range(n)}, key=lambda w: [rank[c] for c in w])
    return {"words": words}
problem(
    "alien_dictionary", "Alien Dictionary", "Hard", "Graphs", ["graphs", "topological sort"],
    """
    class Solution:
        def alienOrder(self, words: List[str]) -> str:
            pass
    """,
    """
    An alien language uses lowercase English letters, but in an unknown order. You're given a list `words` that is **sorted** by the rules of that language.

    Return a string of all the letters that appear in `words`, ordered in a way consistent with the sorting. If several orders fit, return any of them. If no order fits (the list contradicts itself), return `""`.

    Words are compared like in a dictionary: at the first position where they differ, the word with the earlier letter comes first. If one word is a prefix of the other, the shorter word comes first.
    """,
    """
    from collections import deque
    class Solution:
        def alienOrder(self, words):
            after = {c: set() for w in words for c in w}
            waiting = {c: 0 for c in after}
            for a, b in zip(words, words[1:]):
                for x, y in zip(a, b):
                    if x != y:
                        if y not in after[x]:
                            after[x].add(y)
                            waiting[y] += 1
                        break
                else:
                    if len(a) > len(b):
                        return ""
            ready = deque(sorted(c for c in waiting if waiting[c] == 0))
            out = []
            while ready:
                c = ready.popleft()
                out.append(c)
                for d in sorted(after[c]):
                    waiting[d] -= 1
                    if waiting[d] == 0:
                        ready.append(d)
            return "".join(out) if len(out) == len(after) else ""
    """,
    [{"words": ["wrt", "wrf", "er", "ett", "rftt"]}, {"words": ["z", "x"]}, {"words": ["z", "x", "z"]}],
    [{"words": ["abc", "ab"]}, {"words": ["a"]}, {"words": ["ab", "adc"]},
     alien_words(r, "qwertyuiopasdfghjklzxcvbnm", 400, 6), alien_words(r, "zyxwv", 60, 4)],
    ["`1 <= words.length <= 100`", "`1 <= words[i].length <= 100`", "Words contain lowercase English letters."],
    method="alienOrder", compare="checker", checker=ALIEN_CHECK,
)
