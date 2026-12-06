You're given a string `s` of uppercase letters and an integer `k`. You may change any character into any other uppercase letter, at most `k` times in total.

Return the length of the longest substring that can be made of one repeated letter after those changes.

**Example 1**
```
Input: s = "ABAB", k = 2
Output: 4
```

**Example 2**
```
Input: s = "AABABBA", k = 1
Output: 4
```

**Example 3**
```
Input: s = "XYZ", k = 0
Output: 1
```

**Constraints**
- `1 <= s.length <= 10^5`
- `0 <= k <= s.length`
