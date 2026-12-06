Given a list of intervals `[start, end]`, merge every group of overlapping intervals into one, and return the resulting non-overlapping intervals. Intervals that only touch (`[1,4]` and `[4,5]`) count as overlapping.

You may return the answer in any order.

**Example 1**
```
Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
```

**Example 2**
```
Input: intervals = [[1,4],[4,5]]
Output: [[1,5]]
```

**Example 3**
```
Input: intervals = [[4,7],[1,4]]
Output: [[1,7]]
```

**Constraints**
- `1 <= intervals.length <= 10^4`
- `0 <= start <= end <= 10^6`
