You're given two lists for the same binary tree, whose values are all **distinct**:

- `preorder`: values in preorder (node, then left subtree, then right subtree),
- `inorder`: values in inorder (left subtree, then node, then right subtree).

Rebuild the tree and return its root.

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
Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
```

**Example 2**
```
Input: preorder = [-1], inorder = [-1]
Output: [-1]
```

**Example 3**
```
Input: preorder = [1,2], inorder = [1,2]
Output: [1,null,2]
```

**Constraints**
- `1 <= preorder.length <= 3000`
- `inorder` has the same values as `preorder`, all distinct.
