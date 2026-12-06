Design a `Codec` that turns a binary tree into a **string** and back:

- `serialize(root)` returns a string describing the tree,
- `deserialize(data)` rebuilds exactly the same tree from that string.

Pick any format you like. Each test calls `deserialize(serialize(root))` and checks the result matches the original tree.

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
Input: root = [1,2,3,null,null,4,5]
Output: [1,2,3,null,null,4,5]
```

**Example 2**
```
Input: root = []
Output: []
```

**Example 3**
```
Input: root = [-7]
Output: [-7]
```

**Constraints**
- The tree has `0` to `10^4` nodes.
- `-1000 <= Node.val <= 1000`
