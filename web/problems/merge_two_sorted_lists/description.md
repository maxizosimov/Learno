You're given the heads of two sorted linked lists, `list1` and `list2`.

Merge them into one sorted list by linking their existing nodes together, and return the head of the merged list.

Lists are shown as arrays, but your function works with `ListNode` objects:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

**Example 1**
```
Input: list1 = [1,3,5], list2 = [1,2,6]
Output: [1,1,2,3,5,6]
```

**Example 2**
```
Input: list1 = [], list2 = []
Output: []
```

**Example 3**
```
Input: list1 = [], list2 = [4]
Output: [4]
```

**Constraints**
- Each list has `0` to `5000` nodes.
- Both lists are sorted in non-decreasing order.
