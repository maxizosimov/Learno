Letters are encoded as numbers: `"A" → "1"`, `"B" → "2"`, …, `"Z" → "26"`. Given a string of digits `s`, return how many different ways it can be decoded back into letters.

Every piece must map to a letter: `"06"` is not a valid piece, and `0` on its own doesn't decode. If `s` can't be decoded at all, return `0`.

**Example 1**
```
Input: s = "12"
Output: 2
```

**Example 2**
```
Input: s = "226"
Output: 3
```

**Example 3**
```
Input: s = "06"
Output: 0
```

**Constraints**
- `1 <= s.length <= 100`
- `s` contains only digits.
