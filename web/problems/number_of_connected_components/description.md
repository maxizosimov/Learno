A graph has `n` nodes labeled `0` to `n - 1`. Each `[a, b]` in `edges` is an undirected edge between nodes `a` and `b`.

Return the number of **connected components**: groups of nodes that can reach each other, with no path to any other group.

**Example 1**
```
Input: n = 5, edges = [[0,1],[1,2],[3,4]]
Output: 2
```

**Example 2**
```
Input: n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]
Output: 1
```

**Example 3**
```
Input: n = 3, edges = []
Output: 3
```

**Constraints**
- `1 <= n <= 5000`
- No repeated edges or self-loops.
