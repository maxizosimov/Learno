Given strings `s` and `t`, return the **shortest substring** of `s` that contains every character of `t`, including repeats (if `t` has two `a`s, the window needs at least two `a`s).

If no such substring exists, return `""`. If several shortest windows exist, return any of them.

Any valid answer is accepted.

**Example 1**
```
Input: s = "XADOBECODEBANCY", t = "ABC"
Output: "BANC"
```

**Example 2**
```
Input: s = "q", t = "q"
Output: "q"
```

**Example 3**
```
Input: s = "q", t = "qq"
Output: ""
```

**Constraints**
- `1 <= s.length, t.length <= 10^5`
- `s` and `t` contain English letters.

**Follow-up:** can you do it in O(m + n) time?
