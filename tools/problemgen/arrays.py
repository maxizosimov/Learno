from .core import problem, rng
import string

# ---------------- Arrays & Hashing ----------------
r = rng(1)
problem(
    "contains_duplicate", "Contains Duplicate", "Easy", "Arrays & Hashing", ["arrays", "hash set"],
    """
    class Solution:
        def containsDuplicate(self, nums: List[int]) -> bool:
            pass
    """,
    """
    Given an integer array `nums`, return `true` if some value appears **at least twice**, and `false` if every value is different.
    """,
    """
    class Solution:
        def containsDuplicate(self, nums):
            return len(set(nums)) != len(nums)
    """,
    [{"nums": [4, 1, 7, 4]}, {"nums": [5, 6, 7, 8]}, {"nums": [2, 2, 3, 3, 9, 1, 9]}],
    [{"nums": [1]}, {"nums": [-1, 1]}, {"nums": [0, 0]},
     {"nums": r.sample(range(-10**9, 10**9), 50000)},
     {"nums": r.sample(range(-10**9, 10**9), 49999) + [7, 7]}],
    ["`1 <= nums.length <= 10^5`", "`-10^9 <= nums[i] <= 10^9`"],
    method="containsDuplicate",
)

def word(r, n, letters="abcdefghijklmnopqrstuvwxyz"):
    return "".join(r.choice(letters) for _ in range(n))

r = rng(2)
big = word(r, 50000)
shuffled = list(big); r.shuffle(shuffled); shuffled = "".join(shuffled)
problem(
    "valid_anagram", "Valid Anagram", "Easy", "Arrays & Hashing", ["strings", "hash map"],
    """
    class Solution:
        def isAnagram(self, s: str, t: str) -> bool:
            pass
    """,
    """
    Given two strings `s` and `t`, return `true` if `t` is an **anagram** of `s`: it uses exactly the same letters, each the same number of times, in any order. Otherwise return `false`.
    """,
    """
    from collections import Counter
    class Solution:
        def isAnagram(self, s, t):
            return Counter(s) == Counter(t)
    """,
    [{"s": "listen", "t": "silent"}, {"s": "rat", "t": "car"}, {"s": "aab", "t": "abb"}],
    [{"s": "a", "t": "a"}, {"s": "a", "t": "ab"}, {"s": big, "t": shuffled},
     {"s": big, "t": shuffled[:-1] + ("a" if shuffled[-1] != "a" else "b")}],
    ["`1 <= s.length, t.length <= 5 * 10^4`", "`s` and `t` contain only lowercase English letters."],
    followup="what would change if the strings could contain any Unicode character?",
    method="isAnagram",
)

r = rng(3)
def anagram_groups(r, groups, size):
    out = []
    for _ in range(groups):
        base = list(word(r, r.randint(1, 8)))
        variants = set()
        for _ in range(r.randint(1, size)):
            r.shuffle(base)
            variants.add("".join(base))
        out += list(variants)
    r.shuffle(out)
    return out
problem(
    "group_anagrams", "Group Anagrams", "Medium", "Arrays & Hashing", ["strings", "hash map", "sorting"],
    """
    class Solution:
        def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
            pass
    """,
    """
    Given a list of strings `strs`, put the anagrams together: return a list of groups, where every group holds all the strings that are made of exactly the same letters.

    Both the groups and the strings inside each group can be in any order.
    """,
    """
    from collections import defaultdict
    class Solution:
        def groupAnagrams(self, strs):
            groups = defaultdict(list)
            for s in strs:
                groups["".join(sorted(s))].append(s)
            return list(groups.values())
    """,
    [{"strs": ["stop", "pots", "cat", "tops", "act", "dog"]}, {"strs": [""]}, {"strs": ["z"]}],
    [{"strs": ["", "", "b"]}, {"strs": ["abc", "bca", "cab", "xyz", "zyx", "a"]},
     {"strs": anagram_groups(r, 800, 6)}],
    ["`1 <= strs.length <= 10^4`", "`0 <= strs[i].length <= 100`", "Strings contain only lowercase English letters."],
    method="groupAnagrams", compare="unordered_nested",
)

r = rng(4)
def top_k_case(r, k, others):
    values = r.sample(range(-10000, 10000), k + others)
    nums = []
    for i, v in enumerate(values[:k]):
        nums += [v] * (200 - i)
    for v in values[k:]:
        nums += [v] * r.randint(1, 100)
    r.shuffle(nums)
    return {"nums": nums, "k": k}
problem(
    "top_k_frequent", "Top K Frequent Elements", "Medium", "Arrays & Hashing", ["hash map", "heap", "bucket sort"],
    """
    class Solution:
        def topKFrequent(self, nums: List[int], k: int) -> List[int]:
            pass
    """,
    """
    Given an integer array `nums` and an integer `k`, return the `k` values that appear most often. The tests are built so the answer is unique.
    """,
    """
    from collections import Counter
    class Solution:
        def topKFrequent(self, nums, k):
            return [v for v, _ in Counter(nums).most_common(k)]
    """,
    [{"nums": [3, 3, 3, 5, 5, 8], "k": 2}, {"nums": [9], "k": 1}, {"nums": [4, 4, -1, -1, -1, 2], "k": 1}],
    [{"nums": [1, 2, 2, 3, 3, 3], "k": 3}, top_k_case(r, 5, 300), top_k_case(r, 40, 100)],
    ["`1 <= nums.length <= 10^5`", "`k` is between 1 and the number of distinct values."],
    followup="can you beat O(n log n), where n is the length of `nums`?",
    method="topKFrequent", compare="unordered",
)

r = rng(5)
problem(
    "product_except_self", "Product of Array Except Self", "Medium", "Arrays & Hashing", ["arrays", "prefix sums"],
    """
    class Solution:
        def productExceptSelf(self, nums: List[int]) -> List[int]:
            pass
    """,
    """
    Given an integer array `nums`, return an array `answer` where `answer[i]` is the product of every element of `nums` **except** `nums[i]`.

    Solve it in O(n) time **without using division**.
    """,
    """
    class Solution:
        def productExceptSelf(self, nums):
            n = len(nums)
            out = [1] * n
            left = 1
            for i in range(n):
                out[i] = left
                left *= nums[i]
            right = 1
            for i in range(n - 1, -1, -1):
                out[i] *= right
                right *= nums[i]
            return out
    """,
    [{"nums": [2, 3, 4, 5]}, {"nums": [-1, 2, 0, 3]}, {"nums": [7, 1]}],
    [{"nums": [0, 0, 4]}, {"nums": [1, -1, 1, -1]},
     {"nums": (lambda xs: (r.shuffle(xs), xs)[1])([r.choice([-1, 1]) for _ in range(20000)] + [2, -3, 5, 7, -2, 3])},
     {"nums": [r.choice([-1, 1, 2, 3]) for _ in range(12)] + [0] + [r.choice([1, -1]) for _ in range(5000)]}],
    ["`2 <= nums.length <= 10^5`", "`-30 <= nums[i] <= 30`", "Every product fits in a 32-bit integer."],
    followup="can you do it using O(1) extra space, not counting the output array?",
    method="productExceptSelf",
)

r = rng(6)
problem(
    "encode_decode_strings", "Encode and Decode Strings", "Medium", "Arrays & Hashing", ["strings", "design"],
    """
    class Codec:
        def encode(self, strs: List[str]) -> str:
            \"\"\"Turn a list of strings into one string.\"\"\"
            pass

        def decode(self, s: str) -> List[str]:
            \"\"\"Turn the string from encode back into the original list.\"\"\"
            pass
    """,
    """
    Design a `Codec` that can send a list of strings as a **single string**.

    - `encode(strs)` turns the list into one string.
    - `decode(s)` takes that string and returns the original list, exactly.

    The strings can contain any character, including commas, digits, `#` and spaces, so a simple separator isn't enough. Each test calls `decode(encode(strs))` and expects `strs` back.
    """,
    """
    class Codec:
        def encode(self, strs):
            return "".join(f"{len(s)}#{s}" for s in strs)

        def decode(self, s):
            out, i = [], 0
            while i < len(s):
                j = s.index("#", i)
                n = int(s[i:j])
                out.append(s[j + 1:j + 1 + n])
                i = j + 1 + n
            return out
    """,
    [{"strs": ["code", "with", "me"]}, {"strs": ["", "#", "3#a"]}, {"strs": []}],
    [{"strs": ["", ""]}, {"strs": ["a,b", "c d", "12#34", "😀"]},
     {"strs": [word(r, r.randint(0, 20), string.printable) for _ in range(2000)]}],
    ["`0 <= strs.length <= 200`", "`0 <= strs[i].length <= 200`", "Strings may contain any Unicode character."],
    kind="roundtrip", **{"class": "Codec"}, methods=["encode", "decode"],
)

r = rng(7)
problem(
    "longest_consecutive", "Longest Consecutive Sequence", "Medium", "Arrays & Hashing", ["hash set"],
    """
    class Solution:
        def longestConsecutive(self, nums: List[int]) -> int:
            pass
    """,
    """
    Given an unsorted integer array `nums`, return the length of the longest run of consecutive integers (like `5, 6, 7, 8`) whose values all appear in `nums`. Order in the array doesn't matter, and duplicates count once.

    Aim for O(n) time.
    """,
    """
    class Solution:
        def longestConsecutive(self, nums):
            seen = set(nums)
            best = 0
            for v in seen:
                if v - 1 not in seen:
                    n = 1
                    while v + n in seen:
                        n += 1
                    best = max(best, n)
            return best
    """,
    [{"nums": [50, 4, 200, 1, 3, 2]}, {"nums": [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]}, {"nums": []}],
    [{"nums": [1, 2, 0, 1]}, {"nums": [-1]}, {"nums": [9, -1, -2, -3, 8, 10]},
     {"nums": r.sample(range(-10**9, 10**9), 60000)},
     {"nums": (lambda xs: (r.shuffle(xs), xs)[1])(list(range(100, 40100)) + list(range(-5000, 2000, 2)))}],
    ["`0 <= nums.length <= 10^5`", "`-10^9 <= nums[i] <= 10^9`"],
    method="longestConsecutive",
)

# ---------------- Two Pointers ----------------
r = rng(8)
pal = word(r, 20000, "abcXYZ019")
problem(
    "valid_palindrome", "Valid Palindrome", "Easy", "Two Pointers", ["strings", "two pointers"],
    """
    class Solution:
        def isPalindrome(self, s: str) -> bool:
            pass
    """,
    """
    A phrase is a **palindrome** if, after lowercasing every letter and removing everything that isn't a letter or a digit, it reads the same forwards and backwards.

    Given a string `s`, return `true` if it is a palindrome, otherwise `false`.
    """,
    """
    class Solution:
        def isPalindrome(self, s):
            kept = [c.lower() for c in s if c.isalnum()]
            return kept == kept[::-1]
    """,
    [{"s": "Was it a car, or a cat I saw?"}, {"s": "race a car"}, {"s": " "}],
    [{"s": "0P"}, {"s": "ab_a"}, {"s": "No 'x' in Nixon"},
     {"s": pal + "!?" + pal[::-1].lower().swapcase().lower()},
     {"s": pal + "q" + pal[::-1]}],
    ["`1 <= s.length <= 2 * 10^5`", "`s` contains printable ASCII characters."],
    method="isPalindrome",
)

r = rng(9)
problem(
    "three_sum", "3Sum", "Medium", "Two Pointers", ["arrays", "two pointers", "sorting"],
    """
    class Solution:
        def threeSum(self, nums: List[int]) -> List[List[int]]:
            pass
    """,
    """
    Given an integer array `nums`, return every **distinct** triplet of values `[a, b, c]` taken from three different positions of the array, such that `a + b + c == 0`.

    No triplet may appear twice. Triplets and the numbers inside them can be in any order.
    """,
    """
    class Solution:
        def threeSum(self, nums):
            nums = sorted(nums)
            out = []
            for i in range(len(nums) - 2):
                if i and nums[i] == nums[i - 1]:
                    continue
                lo, hi = i + 1, len(nums) - 1
                while lo < hi:
                    total = nums[i] + nums[lo] + nums[hi]
                    if total < 0:
                        lo += 1
                    elif total > 0:
                        hi -= 1
                    else:
                        out.append([nums[i], nums[lo], nums[hi]])
                        lo += 1
                        while lo < hi and nums[lo] == nums[lo - 1]:
                            lo += 1
            return out
    """,
    [{"nums": [-1, 0, 1, 2, -1, -4]}, {"nums": [0, 1, 1]}, {"nums": [0, 0, 0]}],
    [{"nums": [0, 0, 0, 0]}, {"nums": [-2, 0, 1, 1, 2]}, {"nums": [3, -2, 1, 0]},
     {"nums": [r.randint(-100, 100) for _ in range(800)]},
     {"nums": [r.randint(-10**5, 10**5) for _ in range(1500)]}],
    ["`3 <= nums.length <= 3000`", "`-10^5 <= nums[i] <= 10^5`"],
    method="threeSum", compare="unordered_nested",
)

r = rng(10)
problem(
    "container_with_most_water", "Container With Most Water", "Medium", "Two Pointers", ["arrays", "two pointers", "greedy"],
    """
    class Solution:
        def maxArea(self, height: List[int]) -> int:
            pass
    """,
    """
    You're given an array `height`. Picture a vertical wall of height `height[i]` standing at position `i` on the x-axis.

    Choose two walls. Together with the x-axis they form a container, which holds `(j - i) * min(height[i], height[j])` units of water. Return the most water any pair of walls can hold.
    """,
    """
    class Solution:
        def maxArea(self, height):
            lo, hi, best = 0, len(height) - 1, 0
            while lo < hi:
                best = max(best, (hi - lo) * min(height[lo], height[hi]))
                if height[lo] < height[hi]:
                    lo += 1
                else:
                    hi -= 1
            return best
    """,
    [{"height": [2, 8, 6, 2, 5, 4, 8, 3, 7]}, {"height": [1, 1]}, {"height": [4, 3, 2, 1, 4]}],
    [{"height": [1, 2, 1]}, {"height": [0, 0, 0]},
     {"height": [r.randint(0, 10**4) for _ in range(80000)]},
     {"height": list(range(1, 50001))}],
    ["`2 <= height.length <= 10^5`", "`0 <= height[i] <= 10^4`"],
    method="maxArea",
)

# ---------------- Sliding Window ----------------
r = rng(11)
problem(
    "best_time_to_buy_and_sell_stock", "Best Time to Buy and Sell Stock", "Easy", "Sliding Window", ["arrays", "sliding window"],
    """
    class Solution:
        def maxProfit(self, prices: List[int]) -> int:
            pass
    """,
    """
    `prices[i]` is a stock's price on day `i`. You may buy one share on one day and sell it on a **later** day.

    Return the largest profit you can make. If no trade makes money, return `0`.
    """,
    """
    class Solution:
        def maxProfit(self, prices):
            low, best = float("inf"), 0
            for p in prices:
                low = min(low, p)
                best = max(best, p - low)
            return best
    """,
    [{"prices": [8, 2, 6, 1, 4, 7]}, {"prices": [9, 7, 4, 3, 1]}, {"prices": [3, 3, 3]}],
    [{"prices": [5]}, {"prices": [1, 2]}, {"prices": [r.randint(0, 10**4) for _ in range(100000)]},
     {"prices": list(range(100000, 0, -1))}],
    ["`1 <= prices.length <= 10^5`", "`0 <= prices[i] <= 10^4`"],
    method="maxProfit",
)

r = rng(12)
problem(
    "longest_substring_without_repeating", "Longest Substring Without Repeating Characters", "Medium", "Sliding Window",
    ["strings", "sliding window", "hash map"],
    """
    class Solution:
        def lengthOfLongestSubstring(self, s: str) -> int:
            pass
    """,
    """
    Given a string `s`, return the length of the longest **substring** (a contiguous block of characters) in which no character appears more than once.
    """,
    """
    class Solution:
        def lengthOfLongestSubstring(self, s):
            last, start, best = {}, 0, 0
            for i, c in enumerate(s):
                if last.get(c, -1) >= start:
                    start = last[c] + 1
                last[c] = i
                best = max(best, i - start + 1)
            return best
    """,
    [{"s": "abcabcbb"}, {"s": "bbbbb"}, {"s": "pwwkew"}],
    [{"s": ""}, {"s": " "}, {"s": "abba"}, {"s": "dvdf"},
     {"s": word(r, 50000, string.ascii_letters + string.digits + " !?")}],
    ["`0 <= s.length <= 5 * 10^4`", "`s` contains English letters, digits, symbols and spaces."],
    method="lengthOfLongestSubstring",
)

r = rng(13)
problem(
    "longest_repeating_character_replacement", "Longest Repeating Character Replacement", "Medium", "Sliding Window",
    ["strings", "sliding window"],
    """
    class Solution:
        def characterReplacement(self, s: str, k: int) -> int:
            pass
    """,
    """
    You're given a string `s` of uppercase letters and an integer `k`. You may change any character into any other uppercase letter, at most `k` times in total.

    Return the length of the longest substring that can be made of one repeated letter after those changes.
    """,
    """
    from collections import Counter
    class Solution:
        def characterReplacement(self, s, k):
            count = Counter()
            start = top = best = 0
            for i, c in enumerate(s):
                count[c] += 1
                top = max(top, count[c])
                while i - start + 1 - top > k:
                    count[s[start]] -= 1
                    start += 1
                best = max(best, i - start + 1)
            return best
    """,
    [{"s": "ABAB", "k": 2}, {"s": "AABABBA", "k": 1}, {"s": "XYZ", "k": 0}],
    [{"s": "A", "k": 0}, {"s": "AAAA", "k": 4}, {"s": "ABBB", "k": 2},
     {"s": word(r, 80000, "ABC"), "k": 500}, {"s": word(r, 80000, string.ascii_uppercase), "k": 3}],
    ["`1 <= s.length <= 10^5`", "`0 <= k <= s.length`"],
    method="characterReplacement",
)

r = rng(14)
MIN_WINDOW_CHECK = '''
from collections import Counter
def check(inp, out, expected):
    s, t = inp["s"], inp["t"]
    if expected == "":
        return out == ""
    if not isinstance(out, str) or len(out) != len(expected) or out not in s:
        return False
    return not (Counter(t) - Counter(out))
'''
problem(
    "minimum_window_substring", "Minimum Window Substring", "Hard", "Sliding Window", ["strings", "sliding window", "hash map"],
    """
    class Solution:
        def minWindow(self, s: str, t: str) -> str:
            pass
    """,
    """
    Given strings `s` and `t`, return the **shortest substring** of `s` that contains every character of `t`, including repeats (if `t` has two `a`s, the window needs at least two `a`s).

    If no such substring exists, return `""`. If several shortest windows exist, return any of them.
    """,
    """
    from collections import Counter
    class Solution:
        def minWindow(self, s, t):
            need = Counter(t)
            missing = len(t)
            start = best_start = 0
            best_len = float("inf")
            for i, c in enumerate(s):
                if need[c] > 0:
                    missing -= 1
                need[c] -= 1
                while missing == 0:
                    if i - start + 1 < best_len:
                        best_start, best_len = start, i - start + 1
                    need[s[start]] += 1
                    if need[s[start]] > 0:
                        missing += 1
                    start += 1
            return "" if best_len == float("inf") else s[best_start:best_start + best_len]
    """,
    [{"s": "XADOBECODEBANCY", "t": "ABC"}, {"s": "q", "t": "q"}, {"s": "q", "t": "qq"}],
    [{"s": "ab", "t": "b"}, {"s": "aa", "t": "aa"}, {"s": "abc", "t": "d"},
     {"s": word(r, 60000, string.ascii_letters), "t": word(r, 40, string.ascii_letters)},
     {"s": word(r, 60000, "abcde"), "t": "edcbaedcba"}],
    ["`1 <= s.length, t.length <= 10^5`", "`s` and `t` contain English letters."],
    followup="can you do it in O(m + n) time?",
    method="minWindow", compare="checker", checker=MIN_WINDOW_CHECK,
)

# ---------------- Binary Search ----------------
def rotated(r, n):
    values = sorted(r.sample(range(-10**6, 10**6), n))
    k = r.randrange(n)
    return values[k:] + values[:k]

r = rng(15)
problem(
    "find_minimum_in_rotated_sorted_array", "Find Minimum in Rotated Sorted Array", "Medium", "Binary Search", ["binary search"],
    """
    class Solution:
        def findMin(self, nums: List[int]) -> int:
            pass
    """,
    """
    A sorted array of **distinct** integers was rotated: some number of elements were moved from the front to the back, keeping their order. For example `[1,2,3,4,5]` rotated by 2 becomes `[3,4,5,1,2]`.

    Given the rotated array `nums`, return its smallest element in O(log n) time.
    """,
    """
    class Solution:
        def findMin(self, nums):
            lo, hi = 0, len(nums) - 1
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] > nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid
            return nums[lo]
    """,
    [{"nums": [5, 6, 1, 2, 3, 4]}, {"nums": [11, 13, 15, 17]}, {"nums": [2, 1]}],
    [{"nums": [1]}, {"nums": [3, 1, 2]}, {"nums": rotated(r, 5000)}, {"nums": rotated(r, 4999)}],
    ["`1 <= nums.length <= 5000`", "All values are distinct."],
    method="findMin",
)

r = rng(16)
def search_case(r, n, present):
    nums = rotated(r, n)
    target = r.choice(nums) if present else 10**6 + 1
    return {"nums": nums, "target": target}
problem(
    "search_in_rotated_sorted_array", "Search in Rotated Sorted Array", "Medium", "Binary Search", ["binary search"],
    """
    class Solution:
        def search(self, nums: List[int], target: int) -> int:
            pass
    """,
    """
    `nums` is a sorted array of **distinct** integers that may have been rotated (some elements moved from the front to the back, in order), like `[4,5,6,7,0,1,2]`.

    Return the index of `target` in `nums`, or `-1` if it isn't there. Your solution must run in O(log n) time.
    """,
    """
    class Solution:
        def search(self, nums, target):
            lo, hi = 0, len(nums) - 1
            while lo <= hi:
                mid = (lo + hi) // 2
                if nums[mid] == target:
                    return mid
                if nums[lo] <= nums[mid]:
                    if nums[lo] <= target < nums[mid]:
                        hi = mid - 1
                    else:
                        lo = mid + 1
                else:
                    if nums[mid] < target <= nums[hi]:
                        lo = mid + 1
                    else:
                        hi = mid - 1
            return -1
    """,
    [{"nums": [4, 5, 6, 7, 0, 1, 2], "target": 0}, {"nums": [4, 5, 6, 7, 0, 1, 2], "target": 3}, {"nums": [1], "target": 0}],
    [{"nums": [1], "target": 1}, {"nums": [3, 1], "target": 1}, {"nums": [5, 1, 3], "target": 5},
     search_case(r, 5000, True), search_case(r, 5000, True), search_case(r, 5000, False)],
    ["`1 <= nums.length <= 5000`", "All values are distinct."],
    method="search",
)
