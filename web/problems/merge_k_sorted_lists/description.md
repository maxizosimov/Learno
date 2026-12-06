You're given an array `lists` of `k` linked lists, each sorted in ascending order.

Merge them all into one sorted linked list and return its head.

Lists are shown as arrays, but your function works with `ListNode` objects:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

**Example 1**
```
Input: lists = [[1,4,5],[1,3,4],[2,6]]
Output: [1,1,2,3,4,4,5,6]
```

**Example 2**
```
Input: lists = []
Output: []
```

**Example 3**
```
Input: lists = [[]]
Output: []
```

**Constraints**
- `0 <= k <= 10^4`
- Each list has at most `500` nodes, and the total is at most `10^4`.
