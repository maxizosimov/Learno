Design a `Codec` that can send a list of strings as a **single string**.

- `encode(strs)` turns the list into one string.
- `decode(s)` takes that string and returns the original list, exactly.

The strings can contain any character, including commas, digits, `#` and spaces, so a simple separator isn't enough. Each test calls `decode(encode(strs))` and expects `strs` back.

**Example 1**
```
Input: strs = ["code","with","me"]
Output: ["code","with","me"]
```

**Example 2**
```
Input: strs = ["","#","3#a"]
Output: ["","#","3#a"]
```

**Example 3**
```
Input: strs = []
Output: []
```

**Constraints**
- `0 <= strs.length <= 200`
- `0 <= strs[i].length <= 200`
- Strings may contain any Unicode character.
