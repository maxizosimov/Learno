Given the roots of two binary trees, `root` and `subRoot`, return `true` if `root` has a node whose subtree is identical to `subRoot` (same shape and values, all the way down to the leaves). Otherwise return `false`.

A node's subtree is the node plus all of its descendants; `root` counts as a subtree of itself.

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
Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true
```

**Example 2**
```
Input: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]
Output: false
```

**Example 3**
```
Input: root = [1,1], subRoot = [1]
Output: true
```

**Constraints**
- `root` has `1` to `2000` nodes; `subRoot` has `1` to `1000`.
