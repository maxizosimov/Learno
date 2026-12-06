You're given the `root` of a **binary search tree** (every node's left subtree holds smaller values, its right subtree larger ones) and two of its nodes, `p` and `q`.

Return their **lowest common ancestor**: the deepest node that has both `p` and `q` as descendants. A node counts as a descendant of itself.

The examples show `p`, `q` and the answer by their values, but your function receives and returns `TreeNode` objects.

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
Input: root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8
Output: 6
```

**Example 2**
```
Input: root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 4
Output: 2
```

**Example 3**
```
Input: root = [2,1], p = 2, q = 1
Output: 2
```

**Constraints**
- The tree has `2` to `10^4` nodes with distinct values.
- `p != q`, and both are in the tree.
