An island is a grid of cells, `heights[r][c]` being the height of each. The **Pacific** ocean touches the island's top and left edges; the **Atlantic** touches its bottom and right edges.

Rain water flows from a cell to a horizontal or vertical neighbor whose height is **less than or equal** to its own, and from any edge cell into the ocean beside it.

Return the coordinates `[r, c]` of every cell from which water can reach **both** oceans.

You may return the answer in any order.

**Example 1**
```
Input: heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
Output: [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
```

**Example 2**
```
Input: heights = [[7]]
Output: [[0,0]]
```

**Example 3**
```
Input: heights = [[3,3],[3,3]]
Output: [[0,0],[0,1],[1,0],[1,1]]
```

**Constraints**
- `1 <= rows, cols <= 200`
- `0 <= heights[r][c] <= 10^5`
