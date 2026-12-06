Given the roots of two binary trees `p` and `q`, return `true` if they are identical: the same shape, with the same value at every node. Otherwise return `false`.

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
Input: p = [1,2,3], q = [1,2,3]
Output: true
```

**Example 2**
```
Input: p = [1,2], q = [1,null,2]
Output: false
```

**Example 3**
```
Input: p = [1,2,1], q = [1,1,2]
Output: false
```

**Constraints**
- Each tree has `0` to `2000` nodes.
