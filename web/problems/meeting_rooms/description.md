Each `[start, end]` in `intervals` is a meeting. Return `true` if one person could attend all of them, meaning no two meetings overlap. A meeting may start at the moment another ends.

**Example 1**
```
Input: intervals = [[0,30],[5,10],[15,20]]
Output: false
```

**Example 2**
```
Input: intervals = [[7,10],[2,4]]
Output: true
```

**Example 3**
```
Input: intervals = []
Output: true
```

**Constraints**
- `0 <= intervals.length <= 10^4`
- `0 <= start < end <= 10^6`
