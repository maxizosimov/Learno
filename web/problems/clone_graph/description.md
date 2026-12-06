You're given one node of a connected, undirected graph. Return a **deep copy** of the whole graph: brand-new `Node` objects with the same values and the same connections. Don't reuse any node from the input.

```python
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
```

Nodes are numbered `1` to `n` and node `i` has value `i`. The examples show the graph as an adjacency list: the list at index `i - 1` holds the neighbors of node `i`. Your function receives node `1` (or `None` for an empty graph) and should return the copy of node `1`.

**Example 1**
```
Input: node = [[2,4],[1,3],[2,4],[1,3]]
Output: [[2,4],[1,3],[2,4],[1,3]]
```

**Example 2**
```
Input: node = [[]]
Output: [[]]
```

**Example 3**
```
Input: node = []
Output: []
```

**Constraints**
- The graph has `0` to `100` nodes, with values `1` to `n`.
- No repeated edges or self-loops; the graph is connected.
