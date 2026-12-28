# Trees

A tree is a linked list with two arrows: left and right. Nearly every tree question is recursion, so read that topic first if it's shaky.

## The core idea

```text
        8          the root
       / \
      3   10
     / \    \
    1   6    14    leaves have no children
```

Every node is itself the top of a smaller tree. So you can say: *solve the left tree, solve the right tree, then add this node.*

```python
class Tree:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

root = Tree(8, Tree(3, Tree(1), Tree(6)), Tree(10, None, Tree(14)))

def total(node):
    if node is None:          # an empty tree
        return 0
    return node.val + total(node.left) + total(node.right)

print(total(root))  # 42
```

Trust it: `total(node.left)` *is* the total of the left tree. The smallest case is almost always `None`, not the leaf.

## The question to ask

**What does a node need from its children, and what does it tell its parent?** For the sum, it's a number. Sometimes a node has to return two things, or the answer to the question isn't the same as what the parent needs. Then keep the best answer in a variable outside.

## Going deep or going level by level

**Deep first (DFS)** is the recursion above. The only question is when you handle the node:

- before the children: *preorder*, good for copying
- between them: *inorder*, gives a search tree in sorted order
- after them: *postorder*, when you need the children's answers first

**Level by level (BFS)** uses a queue, first in, first out:

```python
from collections import deque

queue = deque([root])
while queue:
    level = []
    for _ in range(len(queue)):     # exactly the nodes of this level
        node = queue.popleft()
        level.append(node.val)
        for child in (node.left, node.right):
            if child:
                queue.append(child)
    print(level)   # [8], then [3, 10], then [1, 6, 14]
```

## Binary search trees (BST)

The tree above has an extra rule: **everything** on the left is smaller, **everything** on the right is bigger. So at every node you know which way to go, like in binary search:

```python
def path_to(node, target):
    path = []
    while node:
        path.append(node.val)
        if node.val == target:
            break
        node = node.left if target < node.val else node.right
    return path

print(path_to(root, 6))  # [8, 3, 6]
```

If the tree is balanced, a million nodes take about 20 steps. If it's one long chain, it's as slow as a list.

## Common mistakes

- Forgetting `if node is None`.
- Checking the BST rule only against the direct children. A node deep on the left must still be smaller than the root.
- Mixing up depth, counted from the top, and height, counted from the bottom.
- Forgetting to `return` the recursive call.

## Read more

- [VisuAlgo: binary search trees, animated](https://visualgo.net/en/bst)
- [VisuAlgo: recursion](https://visualgo.net/en/recursion)
