Given the `root` of a binary search tree and an integer `k`, return the `k`-th smallest value in the tree (counting from 1).

Trees are shown as level-order arrays, where `null` marks a missing child. Your function works with `TreeNode` objects:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

**Example 1**
```
Input: root = [3,1,4,null,2], k = 1
Output: 1
```

**Example 2**
```
Input: root = [5,3,6,2,4,null,null,1], k = 3
Output: 3
```

**Example 3**
```
Input: root = [8], k = 1
Output: 8
```

**Constraints**
- The tree has `n` nodes, `1 <= k <= n <= 10^4`.

**Follow-up:** if the tree changes often and you need the k-th smallest many times, how would you speed it up?
