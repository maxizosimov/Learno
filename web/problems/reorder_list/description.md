You're given the head of a linked list `L0 → L1 → … → Ln-1 → Ln`.

Rearrange it **in place** into `L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → …`, alternating between the front and the back. Change the links between nodes, not the values. Your function returns nothing; the test reads the list starting from `head`.

Lists are shown as arrays, but your function works with `ListNode` objects:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

**Example 1**
```
Input: head = [1,2,3,4]
Output: [1,4,2,3]
```

**Example 2**
```
Input: head = [1,2,3,4,5]
Output: [1,5,2,4,3]
```

**Example 3**
```
Input: head = [7]
Output: [7]
```

**Constraints**
- The list has `1` to `5 * 10^4` nodes.
