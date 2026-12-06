Each `[start, end]` in `intervals` is a meeting. Return the **fewest rooms** needed to hold all of them. A room that frees up at time `t` can be used by a meeting starting at `t`.

**Example 1**
```
Input: intervals = [[0,30],[5,10],[15,20]]
Output: 2
```

**Example 2**
```
Input: intervals = [[7,10],[2,4]]
Output: 1
```

**Example 3**
```
Input: intervals = [[1,5],[5,9],[2,6]]
Output: 2
```

**Constraints**
- `1 <= intervals.length <= 10^4`
- `0 <= start < end <= 10^6`
