Given the `root` of a binary tree, return `true` if it is a valid **binary search tree**:

- every value in a node's left subtree is strictly less than the node's value,
- every value in its right subtree is strictly greater,
- and both subtrees are valid binary search trees too.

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
Input: root = [2,1,3]
Output: true
```

**Example 2**
```
Input: root = [5,1,4,null,null,3,6]
Output: false
```

**Example 3**
```
Input: root = [5,4,6,null,null,3,7]
Output: false
```

**Constraints**
- The tree has `1` to `10^4` nodes.
- `-2^31 <= Node.val <= 2^31 - 1`
