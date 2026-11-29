Given a string `s` containing just the characters `(`, `)`, `{`, `}`, `[` and `]`, decide whether it is valid.

A string is valid if:
1. Every open bracket is closed by the same type of bracket.
2. Open brackets are closed in the correct order.
3. Every close bracket has a matching open bracket.

**Example 1**
```
Input: s = "()"
Output: true
```

**Example 2**
```
Input: s = "()[]{}"
Output: true
```

**Example 3**
```
Input: s = "(]"
Output: false
```

**Example 4**
```
Input: s = "([])"
Output: true
```

**Constraints**
- `1 <= s.length <= 10^4`
- `s` contains only `()[]{}`
