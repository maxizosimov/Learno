Given the `root` of a binary tree, return its **maximum depth**: the number of nodes on the longest path from the root down to a leaf.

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
Input: root = [3,9,20,null,null,15,7]
Output: 3
```

**Example 2**
```
Input: root = [1,null,2]
Output: 2
```

**Example 3**
```
Input: root = []
Output: 0
```

**Constraints**
- The tree has `0` to `3000` nodes.
