Given the head of a linked list, remove the `n`-th node **counting from the end** (`n = 1` is the last node) and return the head of the changed list.

Lists are shown as arrays, but your function works with `ListNode` objects:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

**Example 1**
```
Input: head = [10,20,30,40,50], n = 2
Output: [10,20,30,50]
```

**Example 2**
```
Input: head = [1], n = 1
Output: []
```

**Example 3**
```
Input: head = [1,2], n = 1
Output: [1]
```

**Constraints**
- The list has `1` to `3000` nodes.
- `1 <= n <=` the number of nodes.

**Follow-up:** can you do it in a single pass?
