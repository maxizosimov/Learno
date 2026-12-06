`intervals` is a list of non-overlapping intervals `[start, end]`, sorted by start. Insert `newInterval` into it, merging any intervals that overlap, so the result is still sorted and non-overlapping. Intervals that only touch (`[1,3]` and `[3,5]`) count as overlapping.

Return the resulting list.

**Example 1**
```
Input: intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]
```

**Example 2**
```
Input: intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]
```

**Example 3**
```
Input: intervals = [], newInterval = [5,7]
Output: [[5,7]]
```

**Constraints**
- `0 <= intervals.length <= 10^4`
- `intervals` is sorted by start and has no overlaps.
