You have `n` nodes labeled `0` to `n - 1` and a list of undirected `edges`.

Return `true` if these edges form a valid **tree**: every node is connected, and there are no cycles.

**Example 1**
```
Input: n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]
Output: true
```

**Example 2**
```
Input: n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]
Output: false
```

**Example 3**
```
Input: n = 4, edges = [[0,1],[2,3]]
Output: false
```

**Constraints**
- `1 <= n <= 2000`
- No repeated edges or self-loops.
