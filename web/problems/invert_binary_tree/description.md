Given the `root` of a binary tree, mirror it: swap the left and right child of every node. Return the root.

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
Input: root = [4,2,7,1,3,6,9]
Output: [4,7,2,9,6,3,1]
```

**Example 2**
```
Input: root = [2,1,3]
Output: [2,3,1]
```

**Example 3**
```
Input: root = []
Output: []
```

**Constraints**
- The tree has `0` to `3000` nodes.
