Given a grid of letters `board` and a string `word`, return `true` if `word` can be spelled on the grid.

You spell a word by moving between **horizontally or vertically** neighboring cells, one letter at a time. A cell can't be used twice in the same word.

**Example 1**
```
Input: board = [["c","a","t","s"],["o","x","e","n"],["d","o","g","e"]], word = "cats"
Output: true
```

**Example 2**
```
Input: board = [["c","a","t","s"],["o","x","e","n"],["d","o","g","e"]], word = "dogen"
Output: true
```

**Example 3**
```
Input: board = [["c","a","t","s"],["o","x","e","n"],["d","o","g","e"]], word = "catt"
Output: false
```

**Constraints**
- `1 <= rows, cols <= 6`
- `1 <= word.length <= 15`
- Letters are English, upper or lower case.

**Follow-up:** how would you prune the search to make it faster on boards like the last test?
