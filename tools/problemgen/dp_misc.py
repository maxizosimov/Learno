from .core import problem, rng
import string


def word(r, n, letters=string.ascii_lowercase):
    return "".join(r.choice(letters) for _ in range(n))


# ---------------- 1-D Dynamic Programming ----------------
problem(
    "climbing_stairs", "Climbing Stairs", "Easy", "1-D Dynamic Programming", ["dynamic programming", "math"],
    """
    class Solution:
        def climbStairs(self, n: int) -> int:
            pass
    """,
    """
    A staircase has `n` steps. Each move, you climb either **1 or 2** steps.

    Return how many different sequences of moves take you exactly to the top.
    """,
    """
    class Solution:
        def climbStairs(self, n):
            a, b = 1, 1
            for _ in range(n):
                a, b = b, a + b
            return a
    """,
    [{"n": 2}, {"n": 3}, {"n": 5}],
    [{"n": 1}, {"n": 10}, {"n": 30}, {"n": 45}],
    ["`1 <= n <= 45`"],
    method="climbStairs",
)

r = rng(301)
problem(
    "house_robber", "House Robber", "Medium", "1-D Dynamic Programming", ["dynamic programming"],
    """
    class Solution:
        def rob(self, nums: List[int]) -> int:
            pass
    """,
    """
    Houses stand in a row and `nums[i]` is the money in house `i`. You may take money from any houses, but **never from two neighboring houses** (that sets off an alarm).

    Return the most money you can take.
    """,
    """
    class Solution:
        def rob(self, nums):
            take = skip = 0
            for v in nums:
                take, skip = skip + v, max(take, skip)
            return max(take, skip)
    """,
    [{"nums": [1, 2, 3, 1]}, {"nums": [2, 7, 9, 3, 1]}, {"nums": [5]}],
    [{"nums": [2, 1, 1, 2]}, {"nums": [0, 0]}, {"nums": [r.randint(0, 400) for _ in range(10000)]}],
    ["`1 <= nums.length <= 10^4`", "`0 <= nums[i] <= 400`"],
    method="rob",
)

r = rng(302)
problem(
    "house_robber_ii", "House Robber II", "Medium", "1-D Dynamic Programming", ["dynamic programming"],
    """
    class Solution:
        def rob(self, nums: List[int]) -> int:
            pass
    """,
    """
    Same rules as House Robber (you can't take from two neighboring houses), but now the houses stand in a **circle**: the first and last house are neighbors too.

    Given `nums`, the money in each house, return the most money you can take.
    """,
    """
    class Solution:
        def rob(self, nums):
            def line(xs):
                take = skip = 0
                for v in xs:
                    take, skip = skip + v, max(take, skip)
                return max(take, skip)
            if len(nums) == 1:
                return nums[0]
            return max(line(nums[1:]), line(nums[:-1]))
    """,
    [{"nums": [2, 3, 2]}, {"nums": [1, 2, 3, 1]}, {"nums": [1, 2, 3]}],
    [{"nums": [9]}, {"nums": [4, 1]}, {"nums": [200, 3, 140, 20, 10]}, {"nums": [r.randint(0, 1000) for _ in range(5000)]}],
    ["`1 <= nums.length <= 10^4`", "`0 <= nums[i] <= 1000`"],
    method="rob",
)

r = rng(303)
PALINDROME_CHECK = '''
def check(inp, out, expected):
    return isinstance(out, str) and len(out) == len(expected) and out == out[::-1] and out in inp["s"]
'''
problem(
    "longest_palindromic_substring", "Longest Palindromic Substring", "Medium", "1-D Dynamic Programming",
    ["strings", "dynamic programming", "two pointers"],
    """
    class Solution:
        def longestPalindrome(self, s: str) -> str:
            pass
    """,
    """
    Given a string `s`, return its longest **palindromic substring**: the longest contiguous block of `s` that reads the same forwards and backwards. If there's a tie, return any of them.
    """,
    """
    class Solution:
        def longestPalindrome(self, s):
            best = ""
            for center in range(2 * len(s) - 1):
                lo, hi = center // 2, (center + 1) // 2
                while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                    lo, hi = lo - 1, hi + 1
                if hi - lo - 1 > len(best):
                    best = s[lo + 1:hi]
            return best
    """,
    [{"s": "abacdc"}, {"s": "cbbd"}, {"s": "x"}],
    [{"s": "ac"}, {"s": "aaaa"}, {"s": word(r, 1000, "ab")}, {"s": word(r, 400, "abc") + "racecar" * 3 + word(r, 400, "abc")}],
    ["`1 <= s.length <= 1000`", "`s` has English letters and digits."],
    method="longestPalindrome", compare="checker", checker=PALINDROME_CHECK,
)

r = rng(304)
problem(
    "palindromic_substrings", "Palindromic Substrings", "Medium", "1-D Dynamic Programming", ["strings", "dynamic programming"],
    """
    class Solution:
        def countSubstrings(self, s: str) -> int:
            pass
    """,
    """
    Given a string `s`, return how many of its substrings are **palindromes** (read the same forwards and backwards).

    Substrings at different positions count separately, even when they contain the same letters.
    """,
    """
    class Solution:
        def countSubstrings(self, s):
            count = 0
            for center in range(2 * len(s) - 1):
                lo, hi = center // 2, (center + 1) // 2
                while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                    count += 1
                    lo, hi = lo - 1, hi + 1
            return count
    """,
    [{"s": "abc"}, {"s": "aaa"}, {"s": "abba"}],
    [{"s": "z"}, {"s": word(r, 1000, "ab")}, {"s": "a" * 1000}],
    ["`1 <= s.length <= 1000`", "`s` has lowercase English letters."],
    method="countSubstrings",
)

r = rng(305)
problem(
    "decode_ways", "Decode Ways", "Medium", "1-D Dynamic Programming", ["strings", "dynamic programming"],
    """
    class Solution:
        def numDecodings(self, s: str) -> int:
            pass
    """,
    """
    Letters are encoded as numbers: `"A" → "1"`, `"B" → "2"`, …, `"Z" → "26"`. Given a string of digits `s`, return how many different ways it can be decoded back into letters.

    Every piece must map to a letter: `"06"` is not a valid piece, and `0` on its own doesn't decode. If `s` can't be decoded at all, return `0`.
    """,
    """
    class Solution:
        def numDecodings(self, s):
            prev, cur = 1, (1 if s[0] != "0" else 0)
            for i in range(1, len(s)):
                nxt = cur if s[i] != "0" else 0
                if 10 <= int(s[i - 1:i + 1]) <= 26:
                    nxt += prev
                prev, cur = cur, nxt
            return cur
    """,
    [{"s": "12"}, {"s": "226"}, {"s": "06"}],
    [{"s": "0"}, {"s": "10"}, {"s": "2101"}, {"s": "1201234"}, {"s": "27"},
     {"s": word(r, 100, "12")}, {"s": word(r, 100, "1234567890")}],
    ["`1 <= s.length <= 100`", "`s` contains only digits."],
    method="numDecodings",
)

r = rng(306)
problem(
    "coin_change", "Coin Change", "Medium", "1-D Dynamic Programming", ["dynamic programming", "bfs"],
    """
    class Solution:
        def coinChange(self, coins: List[int], amount: int) -> int:
            pass
    """,
    """
    You're given coin values `coins` (with an unlimited supply of each) and a total `amount`.

    Return the **fewest coins** that add up exactly to `amount`, or `-1` if it can't be done.
    """,
    """
    class Solution:
        def coinChange(self, coins, amount):
            best = [0] + [amount + 1] * amount
            for a in range(1, amount + 1):
                for c in coins:
                    if c <= a and best[a - c] + 1 < best[a]:
                        best[a] = best[a - c] + 1
            return best[amount] if best[amount] <= amount else -1
    """,
    [{"coins": [1, 2, 5], "amount": 11}, {"coins": [2], "amount": 3}, {"coins": [1], "amount": 0}],
    [{"coins": [1, 3, 4], "amount": 6}, {"coins": [186, 419, 83, 408], "amount": 6249},
     {"coins": [7, 11], "amount": 9999}, {"coins": [2, 4, 6], "amount": 9999}],
    ["`1 <= coins.length <= 12`", "`1 <= coins[i] <= 2^31 - 1`", "`0 <= amount <= 10^4`"],
    method="coinChange",
)

r = rng(307)
def product_array(r, n):
    out = []
    while len(out) < n:
        out += [r.choice([-2, -1, 1, 2, 3, -3]) for _ in range(r.randint(1, 18))] + [0]
    return out[:n]
problem(
    "maximum_product_subarray", "Maximum Product Subarray", "Medium", "1-D Dynamic Programming", ["dynamic programming", "arrays"],
    """
    class Solution:
        def maxProduct(self, nums: List[int]) -> int:
            pass
    """,
    """
    Given an integer array `nums`, find the non-empty **contiguous subarray** with the largest product, and return that product.
    """,
    """
    class Solution:
        def maxProduct(self, nums):
            best = hi = lo = nums[0]
            for v in nums[1:]:
                hi, lo = max(v, hi * v, lo * v), min(v, hi * v, lo * v)
                best = max(best, hi)
            return best
    """,
    [{"nums": [2, 3, -2, 4]}, {"nums": [-2, 0, -1]}, {"nums": [-2, 3, -4]}],
    [{"nums": [-5]}, {"nums": [0, 2]}, {"nums": [-1, -1, -1]}, {"nums": product_array(r, 20000)}],
    ["`1 <= nums.length <= 2 * 10^4`", "`-10 <= nums[i] <= 10`", "Every subarray's product fits in a 32-bit integer."],
    method="maxProduct",
)

r = rng(308)
problem(
    "word_break", "Word Break", "Medium", "1-D Dynamic Programming", ["dynamic programming", "strings", "hash set"],
    """
    class Solution:
        def wordBreak(self, s: str, wordDict: List[str]) -> bool:
            pass
    """,
    """
    Given a string `s` and a list of words `wordDict`, return `true` if `s` can be split into a sequence of one or more dictionary words (with no letters left over). A word can be used any number of times.
    """,
    """
    class Solution:
        def wordBreak(self, s, wordDict):
            words = set(wordDict)
            lengths = {len(w) for w in words}
            ok = [True] + [False] * len(s)
            for i in range(1, len(s) + 1):
                ok[i] = any(n <= i and ok[i - n] and s[i - n:i] in words for n in lengths)
            return ok[-1]
    """,
    [{"s": "applepie", "wordDict": ["apple", "pie"]}, {"s": "catsandog", "wordDict": ["cats", "dog", "sand", "and", "cat"]},
     {"s": "aaaa", "wordDict": ["aa"]}],
    [{"s": "a", "wordDict": ["b"]}, {"s": "a" * 150 + "b", "wordDict": ["a", "aa", "aaa", "aaaa"]},
     {"s": "a" * 300, "wordDict": ["a", "aa", "aaa", "aaaa", "aaaaa"]},
     {"s": "".join(r.choice(["leet", "code", "le", "et", "cod"]) for _ in range(70)), "wordDict": ["leet", "code", "le", "et", "cod"]}],
    ["`1 <= s.length <= 300`", "`1 <= wordDict.length <= 1000`", "All words are distinct lowercase strings."],
    method="wordBreak",
)

r = rng(309)
problem(
    "longest_increasing_subsequence", "Longest Increasing Subsequence", "Medium", "1-D Dynamic Programming",
    ["dynamic programming", "binary search"],
    """
    class Solution:
        def lengthOfLIS(self, nums: List[int]) -> int:
            pass
    """,
    """
    Given an integer array `nums`, return the length of its longest **strictly increasing subsequence**: values picked from left to right (not necessarily next to each other), each larger than the one before.
    """,
    """
    import bisect
    class Solution:
        def lengthOfLIS(self, nums):
            tails = []
            for v in nums:
                i = bisect.bisect_left(tails, v)
                if i == len(tails):
                    tails.append(v)
                else:
                    tails[i] = v
            return len(tails)
    """,
    [{"nums": [10, 9, 2, 5, 3, 7, 101, 18]}, {"nums": [0, 1, 0, 3, 2, 3]}, {"nums": [7, 7, 7, 7]}],
    [{"nums": [4]}, {"nums": list(range(2500, 0, -1))}, {"nums": [r.randint(-10**4, 10**4) for _ in range(2500)]}],
    ["`1 <= nums.length <= 2500`", "`-10^4 <= nums[i] <= 10^4`"],
    followup="can you get it down to O(n log n)?",
    method="lengthOfLIS",
)

# ---------------- 2-D Dynamic Programming ----------------
problem(
    "unique_paths", "Unique Paths", "Medium", "2-D Dynamic Programming", ["dynamic programming", "math"],
    """
    class Solution:
        def uniquePaths(self, m: int, n: int) -> int:
            pass
    """,
    """
    A robot starts in the top-left cell of an `m × n` grid and wants to reach the bottom-right cell. It can only move **right** or **down**, one cell at a time.

    Return the number of different paths it can take.
    """,
    """
    class Solution:
        def uniquePaths(self, m, n):
            row = [1] * n
            for _ in range(1, m):
                for j in range(1, n):
                    row[j] += row[j - 1]
            return row[-1]
    """,
    [{"m": 3, "n": 7}, {"m": 3, "n": 2}, {"m": 1, "n": 1}],
    [{"m": 1, "n": 100}, {"m": 10, "n": 10}, {"m": 23, "n": 12}, {"m": 17, "n": 17}],
    ["`1 <= m, n <= 100`", "The answer is at most `2 * 10^9`."],
    method="uniquePaths",
)

r = rng(310)
problem(
    "longest_common_subsequence", "Longest Common Subsequence", "Medium", "2-D Dynamic Programming", ["dynamic programming", "strings"],
    """
    class Solution:
        def longestCommonSubsequence(self, text1: str, text2: str) -> int:
            pass
    """,
    """
    A **subsequence** of a string is what's left after deleting any number of characters (possibly none) without changing the order of the rest: `"ace"` is a subsequence of `"abcde"`.

    Given `text1` and `text2`, return the length of their longest common subsequence, or `0` if they share none.
    """,
    """
    class Solution:
        def longestCommonSubsequence(self, text1, text2):
            prev = [0] * (len(text2) + 1)
            for a in text1:
                cur = [0]
                for j, b in enumerate(text2):
                    cur.append(prev[j] + 1 if a == b else max(prev[j + 1], cur[j]))
                prev = cur
            return prev[-1]
    """,
    [{"text1": "abcde", "text2": "ace"}, {"text1": "abc", "text2": "abc"}, {"text1": "abc", "text2": "def"}],
    [{"text1": "a", "text2": "a"}, {"text1": "bsbininm", "text2": "jmjkbkjkv"},
     {"text1": word(r, 1000, "abcd"), "text2": word(r, 1000, "abcd")}],
    ["`1 <= text1.length, text2.length <= 1000`", "Both have lowercase English letters."],
    method="longestCommonSubsequence",
)

# ---------------- Greedy ----------------
r = rng(311)
problem(
    "maximum_subarray", "Maximum Subarray", "Medium", "Greedy", ["arrays", "dynamic programming", "greedy"],
    """
    class Solution:
        def maxSubArray(self, nums: List[int]) -> int:
            pass
    """,
    """
    Given an integer array `nums`, find the non-empty **contiguous subarray** with the largest sum, and return that sum.
    """,
    """
    class Solution:
        def maxSubArray(self, nums):
            best = cur = nums[0]
            for v in nums[1:]:
                cur = max(v, cur + v)
                best = max(best, cur)
            return best
    """,
    [{"nums": [-2, 1, -3, 4, -1, 2, 1, -5, 4]}, {"nums": [1]}, {"nums": [5, 4, -1, 7, 8]}],
    [{"nums": [-3, -1, -2]}, {"nums": [r.randint(-10**4, 10**4) for _ in range(100000)]}],
    ["`1 <= nums.length <= 10^5`", "`-10^4 <= nums[i] <= 10^4`"],
    followup="try a divide-and-conquer solution too.",
    method="maxSubArray",
)

r = rng(312)
def jumps(r, n, reachable):
    nums = [r.randint(1, 4) for _ in range(n)]
    if not reachable:  # nothing before `stop` can jump past it, and nums[stop] is 0
        stop = n // 2
        for i in range(stop - 4, stop):
            nums[i] = min(nums[i], stop - i)
        nums[stop] = 0
    return {"nums": nums}
problem(
    "jump_game", "Jump Game", "Medium", "Greedy", ["arrays", "greedy"],
    """
    class Solution:
        def canJump(self, nums: List[int]) -> bool:
            pass
    """,
    """
    You start at index `0` of the array `nums`. From index `i` you can jump forward **up to** `nums[i]` positions.

    Return `true` if you can reach the last index, otherwise `false`.
    """,
    """
    class Solution:
        def canJump(self, nums):
            reach = 0
            for i, v in enumerate(nums):
                if i > reach:
                    return False
                reach = max(reach, i + v)
            return True
    """,
    [{"nums": [2, 3, 1, 1, 4]}, {"nums": [3, 2, 1, 0, 4]}, {"nums": [0]}],
    [{"nums": [0, 1]}, {"nums": [1, 0, 1]}, {"nums": [2, 0, 0]}, jumps(r, 10000, True), jumps(r, 10000, False)],
    ["`1 <= nums.length <= 10^4`", "`0 <= nums[i] <= 10^5`"],
    method="canJump",
)

# ---------------- Intervals ----------------
def random_intervals(r, n, span, length):
    out = []
    for _ in range(n):
        a = r.randint(0, span)
        out.append([a, a + r.randint(1, length)])
    return out

def disjoint_sorted(r, n):
    points = sorted(r.sample(range(0, 10**5), 2 * n))
    return [[points[2 * i], points[2 * i + 1]] for i in range(n)]

r = rng(313)
problem(
    "insert_interval", "Insert Interval", "Medium", "Intervals", ["intervals", "arrays"],
    """
    class Solution:
        def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
            pass
    """,
    """
    `intervals` is a list of non-overlapping intervals `[start, end]`, sorted by start. Insert `newInterval` into it, merging any intervals that overlap, so the result is still sorted and non-overlapping. Intervals that only touch (`[1,3]` and `[3,5]`) count as overlapping.

    Return the resulting list.
    """,
    """
    class Solution:
        def insert(self, intervals, newInterval):
            start, end = newInterval
            left = [iv for iv in intervals if iv[1] < start]
            right = [iv for iv in intervals if iv[0] > end]
            middle = [iv for iv in intervals if not (iv[1] < start or iv[0] > end)]
            if middle:
                start = min(start, middle[0][0])
                end = max(end, middle[-1][1])
            return left + [[start, end]] + right
    """,
    [{"intervals": [[1, 3], [6, 9]], "newInterval": [2, 5]},
     {"intervals": [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], "newInterval": [4, 8]},
     {"intervals": [], "newInterval": [5, 7]}],
    [{"intervals": [[1, 5]], "newInterval": [6, 8]}, {"intervals": [[3, 5]], "newInterval": [1, 2]},
     {"intervals": [[1, 5]], "newInterval": [5, 7]},
     {"intervals": disjoint_sorted(r, 5000), "newInterval": [30000, 60000]},
     {"intervals": disjoint_sorted(r, 5000), "newInterval": [10**5 + 1, 10**5 + 2]}],
    ["`0 <= intervals.length <= 10^4`", "`intervals` is sorted by start and has no overlaps."],
    method="insert",
)

r = rng(314)
problem(
    "merge_intervals", "Merge Intervals", "Medium", "Intervals", ["intervals", "sorting"],
    """
    class Solution:
        def merge(self, intervals: List[List[int]]) -> List[List[int]]:
            pass
    """,
    """
    Given a list of intervals `[start, end]`, merge every group of overlapping intervals into one, and return the resulting non-overlapping intervals. Intervals that only touch (`[1,4]` and `[4,5]`) count as overlapping.
    """,
    """
    class Solution:
        def merge(self, intervals):
            out = []
            for s, e in sorted(intervals):
                if out and s <= out[-1][1]:
                    out[-1][1] = max(out[-1][1], e)
                else:
                    out.append([s, e])
            return out
    """,
    [{"intervals": [[1, 3], [2, 6], [8, 10], [15, 18]]}, {"intervals": [[1, 4], [4, 5]]}, {"intervals": [[4, 7], [1, 4]]}],
    [{"intervals": [[1, 4]]}, {"intervals": [[1, 4], [2, 3]]}, {"intervals": random_intervals(r, 10000, 10**6, 200)}],
    ["`1 <= intervals.length <= 10^4`", "`0 <= start <= end <= 10^6`"],
    method="merge", compare="unordered",
)

r = rng(315)
problem(
    "non_overlapping_intervals", "Non-overlapping Intervals", "Medium", "Intervals", ["intervals", "greedy", "sorting"],
    """
    class Solution:
        def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
            pass
    """,
    """
    Given a list of intervals `[start, end]`, return the **fewest intervals you must remove** so that the rest don't overlap. Intervals that only touch (`[1,2]` and `[2,3]`) don't overlap.
    """,
    """
    class Solution:
        def eraseOverlapIntervals(self, intervals):
            removed, end = 0, float("-inf")
            for s, e in sorted(intervals, key=lambda iv: iv[1]):
                if s >= end:
                    end = e
                else:
                    removed += 1
            return removed
    """,
    [{"intervals": [[1, 2], [2, 3], [3, 4], [1, 3]]}, {"intervals": [[1, 2], [1, 2], [1, 2]]}, {"intervals": [[1, 2], [2, 3]]}],
    [{"intervals": [[0, 5]]}, {"intervals": [[1, 100], [11, 22], [1, 11], [2, 12]]},
     {"intervals": random_intervals(r, 20000, 10**5, 50)}],
    ["`1 <= intervals.length <= 10^5`", "`start < end`"],
    method="eraseOverlapIntervals",
)

r = rng(316)
problem(
    "meeting_rooms", "Meeting Rooms", "Easy", "Intervals", ["intervals", "sorting"],
    """
    class Solution:
        def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
            pass
    """,
    """
    Each `[start, end]` in `intervals` is a meeting. Return `true` if one person could attend all of them, meaning no two meetings overlap. A meeting may start at the moment another ends.
    """,
    """
    class Solution:
        def canAttendMeetings(self, intervals):
            ordered = sorted(intervals)
            return all(a[1] <= b[0] for a, b in zip(ordered, ordered[1:]))
    """,
    [{"intervals": [[0, 30], [5, 10], [15, 20]]}, {"intervals": [[7, 10], [2, 4]]}, {"intervals": []}],
    [{"intervals": [[1, 5], [5, 9]]}, {"intervals": [[0, 1]]},
     {"intervals": (lambda iv: (r.shuffle(iv), iv)[1])(disjoint_sorted(r, 8000))},
     {"intervals": (lambda iv: (r.shuffle(iv), iv)[1])(disjoint_sorted(r, 8000) + [[50000, 50002]])}],
    ["`0 <= intervals.length <= 10^4`", "`0 <= start < end <= 10^6`"],
    method="canAttendMeetings",
)

r = rng(317)
problem(
    "meeting_rooms_ii", "Meeting Rooms II", "Medium", "Intervals", ["intervals", "heap", "sorting"],
    """
    class Solution:
        def minMeetingRooms(self, intervals: List[List[int]]) -> int:
            pass
    """,
    """
    Each `[start, end]` in `intervals` is a meeting. Return the **fewest rooms** needed to hold all of them. A room that frees up at time `t` can be used by a meeting starting at `t`.
    """,
    """
    class Solution:
        def minMeetingRooms(self, intervals):
            events = sorted([(s, 1) for s, _ in intervals] + [(e, -1) for _, e in intervals])
            rooms = best = 0
            for _, change in events:
                rooms += change
                best = max(best, rooms)
            return best
    """,
    [{"intervals": [[0, 30], [5, 10], [15, 20]]}, {"intervals": [[7, 10], [2, 4]]}, {"intervals": [[1, 5], [5, 9], [2, 6]]}],
    [{"intervals": [[1, 2]]}, {"intervals": [[1, 10]] * 4}, {"intervals": random_intervals(r, 10000, 10**5, 300)}],
    ["`1 <= intervals.length <= 10^4`", "`0 <= start < end <= 10^6`"],
    method="minMeetingRooms",
)

# ---------------- Math & Geometry ----------------
def matrix(r, rows, cols, lo=-1000, hi=1000):
    return [[r.randint(lo, hi) for _ in range(cols)] for _ in range(rows)]

r = rng(318)
problem(
    "rotate_image", "Rotate Image", "Medium", "Math & Geometry", ["matrix", "math"],
    """
    class Solution:
        def rotate(self, matrix: List[List[int]]) -> None:
            \"\"\"Change matrix in place; don't return anything.\"\"\"
            pass
    """,
    """
    Given an `n × n` matrix, rotate it **90 degrees clockwise**, changing it **in place** (don't build and return a new matrix). The test reads `matrix` after your function runs.
    """,
    """
    class Solution:
        def rotate(self, matrix):
            n = len(matrix)
            for i in range(n):
                for j in range(i + 1, n):
                    matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
            for row in matrix:
                row.reverse()
    """,
    [{"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}, {"matrix": [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]},
     {"matrix": [[1, 2], [3, 4]]}],
    [{"matrix": [[1]]}, {"matrix": matrix(r, 20, 20)}, {"matrix": matrix(r, 99, 99)}],
    ["`1 <= n <= 100`", "`-1000 <= matrix[i][j] <= 1000`"],
    method="rotate", returns_arg="matrix",
)

r = rng(319)
problem(
    "spiral_matrix", "Spiral Matrix", "Medium", "Math & Geometry", ["matrix", "simulation"],
    """
    class Solution:
        def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
            pass
    """,
    """
    Given an `m × n` matrix, return all of its values in **spiral order**: start at the top-left, go right along the top row, down the right column, left along the bottom row, up the left column, and keep spiraling inwards.
    """,
    """
    class Solution:
        def spiralOrder(self, matrix):
            out = []
            grid = [row[:] for row in matrix]
            while grid:
                out += grid.pop(0)
                grid = [list(row) for row in zip(*grid)][::-1]
            return out
    """,
    [{"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}, {"matrix": [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]}, {"matrix": [[7]]}],
    [{"matrix": [[1], [2], [3]]}, {"matrix": [[1, 2, 3]]}, {"matrix": matrix(r, 10, 17)}, {"matrix": matrix(r, 60, 45)}],
    ["`1 <= m, n <= 100`"],
    method="spiralOrder",
)

r = rng(320)
def zero_matrix(r, rows, cols, zeros):
    m = matrix(r, rows, cols, 1, 9)
    for _ in range(zeros):
        m[r.randrange(rows)][r.randrange(cols)] = 0
    return m
problem(
    "set_matrix_zeroes", "Set Matrix Zeroes", "Medium", "Math & Geometry", ["matrix", "hash set"],
    """
    class Solution:
        def setZeroes(self, matrix: List[List[int]]) -> None:
            \"\"\"Change matrix in place; don't return anything.\"\"\"
            pass
    """,
    """
    Given an `m × n` integer matrix, wherever a cell is `0`, set its **entire row and column** to `0`. Do it **in place**; the test reads `matrix` after your function runs.

    Only zeros that were in the original matrix count: zeros you write shouldn't spread further.
    """,
    """
    class Solution:
        def setZeroes(self, matrix):
            rows = {i for i, row in enumerate(matrix) for v in row if v == 0}
            cols = {j for row in matrix for j, v in enumerate(row) if v == 0}
            for i, row in enumerate(matrix):
                for j in range(len(row)):
                    if i in rows or j in cols:
                        row[j] = 0
    """,
    [{"matrix": [[1, 1, 1], [1, 0, 1], [1, 1, 1]]}, {"matrix": [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]}, {"matrix": [[4]]}],
    [{"matrix": [[0]]}, {"matrix": [[1, 0]]}, {"matrix": zero_matrix(r, 50, 70, 6)}, {"matrix": zero_matrix(r, 150, 150, 3)}],
    ["`1 <= m, n <= 200`"],
    followup="can you do it with O(1) extra space?",
    method="setZeroes", returns_arg="matrix",
)

# ---------------- Bit Manipulation ----------------
r = rng(321)
problem(
    "number_of_1_bits", "Number of 1 Bits", "Easy", "Bit Manipulation", ["bit manipulation"],
    """
    class Solution:
        def hammingWeight(self, n: int) -> int:
            pass
    """,
    """
    Given a positive integer `n`, return how many `1` bits its binary form has (its **Hamming weight**).
    """,
    """
    class Solution:
        def hammingWeight(self, n):
            count = 0
            while n:
                n &= n - 1
                count += 1
            return count
    """,
    [{"n": 11}, {"n": 128}, {"n": 2147483645}],
    [{"n": 1}, {"n": 2**31 - 1}, {"n": 2**30}] + [{"n": r.randint(1, 2**31 - 1)} for _ in range(5)],
    ["`1 <= n <= 2^31 - 1`"],
    method="hammingWeight",
)

problem(
    "counting_bits", "Counting Bits", "Easy", "Bit Manipulation", ["bit manipulation", "dynamic programming"],
    """
    class Solution:
        def countBits(self, n: int) -> List[int]:
            pass
    """,
    """
    Given an integer `n`, return a list `ans` of length `n + 1` where `ans[i]` is the number of `1` bits in the binary form of `i`.
    """,
    """
    class Solution:
        def countBits(self, n):
            ans = [0] * (n + 1)
            for i in range(1, n + 1):
                ans[i] = ans[i >> 1] + (i & 1)
            return ans
    """,
    [{"n": 2}, {"n": 5}, {"n": 0}],
    [{"n": 1}, {"n": 64}, {"n": 50000}],
    ["`0 <= n <= 10^5`"],
    followup="can you do it in O(n), without counting each number's bits from scratch?",
    method="countBits",
)

r = rng(322)
problem(
    "reverse_bits", "Reverse Bits", "Easy", "Bit Manipulation", ["bit manipulation"],
    """
    class Solution:
        def reverseBits(self, n: int) -> int:
            pass
    """,
    """
    Treat `n` as a **32-bit unsigned integer**: write it as exactly 32 binary digits, padding with leading zeros. Reverse the order of those 32 bits and return the resulting number.

    For example, `n = 1` is `000…0001`, which reversed is `1000…000`, or `2147483648`.
    """,
    """
    class Solution:
        def reverseBits(self, n):
            out = 0
            for _ in range(32):
                out = (out << 1) | (n & 1)
                n >>= 1
            return out
    """,
    [{"n": 43261596}, {"n": 1}, {"n": 4294967293}],
    [{"n": 0}, {"n": 2**32 - 1}, {"n": 2**31}] + [{"n": r.randint(0, 2**32 - 1)} for _ in range(5)],
    ["`0 <= n <= 2^32 - 1`"],
    method="reverseBits",
)

r = rng(323)
def missing(r, n):
    nums = list(range(n + 1))
    nums.remove(r.randint(0, n))
    r.shuffle(nums)
    return {"nums": nums}
problem(
    "missing_number", "Missing Number", "Easy", "Bit Manipulation", ["bit manipulation", "math", "arrays"],
    """
    class Solution:
        def missingNumber(self, nums: List[int]) -> int:
            pass
    """,
    """
    `nums` holds `n` distinct numbers taken from the range `0` to `n` (inclusive), so exactly one number in that range is missing. Return it.
    """,
    """
    class Solution:
        def missingNumber(self, nums):
            n = len(nums)
            return n * (n + 1) // 2 - sum(nums)
    """,
    [{"nums": [3, 0, 1]}, {"nums": [0, 1]}, {"nums": [9, 6, 4, 2, 3, 5, 7, 0, 1]}],
    [{"nums": [0]}, {"nums": [1]}, missing(r, 10000), missing(r, 10000)],
    ["`1 <= n <= 10^4`", "All numbers are distinct."],
    followup="can you do it with O(1) extra space and O(n) time?",
    method="missingNumber",
)

r = rng(324)
problem(
    "sum_of_two_integers", "Sum of Two Integers", "Medium", "Bit Manipulation", ["bit manipulation", "math"],
    """
    class Solution:
        def getSum(self, a: int, b: int) -> int:
            pass
    """,
    """
    Given two integers `a` and `b`, return `a + b` **without using the `+` or `-` operators** (or `sum`). Use bit operations instead.

    The tests can't check which operators you used, so this one is on your honor. Watch out: Python integers have no fixed width, so negative numbers need extra care compared with 32-bit languages.
    """,
    """
    class Solution:
        def getSum(self, a, b):
            mask = 0xFFFFFFFF
            while b & mask:
                a, b = a ^ b, (a & b) << 1
            a &= mask
            return a if a <= 0x7FFFFFFF else ~(a ^ mask)
    """,
    [{"a": 1, "b": 2}, {"a": 2, "b": 3}, {"a": -4, "b": 9}],
    [{"a": -1, "b": 1}, {"a": -7, "b": -8}, {"a": 0, "b": 0}, {"a": 1000, "b": -1000}]
    + [{"a": r.randint(-1000, 1000), "b": r.randint(-1000, 1000)} for _ in range(5)],
    ["`-1000 <= a, b <= 1000`"],
    method="getSum",
)
