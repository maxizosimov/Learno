Given an `m × n` integer matrix, wherever a cell is `0`, set its **entire row and column** to `0`. Do it **in place**; the test reads `matrix` after your function runs.

Only zeros that were in the original matrix count: zeros you write shouldn't spread further.

**Example 1**
```
Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]
```

**Example 2**
```
Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
```

**Example 3**
```
Input: matrix = [[4]]
Output: [[4]]
```

**Constraints**
- `1 <= m, n <= 200`

**Follow-up:** can you do it with O(1) extra space?
