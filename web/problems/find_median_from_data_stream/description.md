The **median** of a list of numbers is the middle value once they're sorted. With an even count, it's the average of the two middle values (the median of `[2, 3]` is `2.5`).

Implement `MedianFinder`:

- `MedianFinder()` starts with no numbers.
- `addNum(num)` adds an integer.
- `findMedian()` returns the median of all numbers added so far. It's only called after at least one number was added.

Each test is a list of operations and their arguments; the expected output lists every call's return value.

**Example 1**
```
Input:
["MedianFinder","addNum","addNum","findMedian","addNum","findMedian"]
[[],[1],[2],[],[3],[]]
Output:
[null,null,null,1.5,null,2.0]
```

**Example 2**
```
Input:
["MedianFinder","addNum","findMedian"]
[[],[-7],[]]
Output:
[null,null,-7.0]
```

**Constraints**
- `-10^5 <= num <= 10^5`
- At most `5 * 10^4` calls in total.

**Follow-up:** if every number were between 0 and 100, how could you make it faster?
