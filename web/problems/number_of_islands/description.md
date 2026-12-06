You're given a map `grid` where `"1"` is land and `"0"` is water. An **island** is a group of land cells connected horizontally or vertically (not diagonally). Everything outside the grid is water.

Return the number of islands.

**Example 1**
```
Input: grid = [["1","1","0","0"],["1","0","0","1"],["0","0","1","1"],["0","0","0","0"]]
Output: 2
```

**Example 2**
```
Input: grid = [["1","1","1"],["0","1","0"],["1","1","1"]]
Output: 1
```

**Example 3**
```
Input: grid = [["0"]]
Output: 0
```

**Constraints**
- `1 <= rows, cols <= 300`
- Each cell is `"0"` or `"1"`.
