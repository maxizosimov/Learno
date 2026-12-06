Given a list of intervals `[start, end]`, return the **fewest intervals you must remove** so that the rest don't overlap. Intervals that only touch (`[1,2]` and `[2,3]`) don't overlap.

**Example 1**
```
Input: intervals = [[1,2],[2,3],[3,4],[1,3]]
Output: 1
```

**Example 2**
```
Input: intervals = [[1,2],[1,2],[1,2]]
Output: 2
```

**Example 3**
```
Input: intervals = [[1,2],[2,3]]
Output: 0
```

**Constraints**
- `1 <= intervals.length <= 10^5`
- `start < end`
