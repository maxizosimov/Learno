Given the `root` of a binary tree, return its values level by level: a list with one inner list per depth, each holding that level's values from left to right.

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
Output: [[3],[9,20],[15,7]]
```

**Example 2**
```
Input: root = [1]
Output: [[1]]
```

**Example 3**
```
Input: root = []
Output: []
```

**Constraints**
- The tree has `0` to `2000` nodes.
