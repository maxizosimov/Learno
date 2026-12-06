A **subsequence** of a string is what's left after deleting any number of characters (possibly none) without changing the order of the rest: `"ace"` is a subsequence of `"abcde"`.

Given `text1` and `text2`, return the length of their longest common subsequence, or `0` if they share none.

**Example 1**
```
Input: text1 = "abcde", text2 = "ace"
Output: 3
```

**Example 2**
```
Input: text1 = "abc", text2 = "abc"
Output: 3
```

**Example 3**
```
Input: text1 = "abc", text2 = "def"
Output: 0
```

**Constraints**
- `1 <= text1.length, text2.length <= 1000`
- Both have lowercase English letters.
