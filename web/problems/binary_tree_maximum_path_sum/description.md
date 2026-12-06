A **path** in a binary tree is a sequence of nodes where each pair of neighbors is connected by an edge, and no node appears twice. It doesn't have to pass through the root, and it can go up and then down (through a node's left child, the node, and its right child).

Given the `root` of a non-empty tree, return the largest possible **sum of values** along any path with at least one node.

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
Input: root = [1,2,3]
Output: 6
```

**Example 2**
```
Input: root = [-10,9,20,null,null,15,7]
Output: 42
```

**Example 3**
```
Input: root = [-3]
Output: -3
```

**Constraints**
- The tree has `1` to `3 * 10^4` nodes.
- `-1000 <= Node.val <= 1000`
