Given the head of a linked list, return `true` if the list has a **cycle**: following `next` pointers eventually brings you back to a node you've already visited. Otherwise return `false`.

In the examples, `pos` is the index of the node the last node points back to, or `-1` for no cycle. Your function only receives `head`.

Lists are shown as arrays, but your function works with `ListNode` objects:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

**Example 1**
```
Input: head = [3,2,0,-4], pos = 1
Output: true
```

**Example 2**
```
Input: head = [1,2], pos = 0
Output: true
```

**Example 3**
```
Input: head = [1], pos = -1
Output: false
```

**Constraints**
- The list has `0` to `10^4` nodes.
- `pos` is `-1` or a valid index.

**Follow-up:** can you solve it using O(1) extra memory?
