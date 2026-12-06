You're given a grid of letters `board` and a list of distinct strings `words`. Return every word from `words` that can be spelled on the board.

A word is spelled by moving between **horizontally or vertically** neighboring cells, one letter at a time, and the same cell can't be used twice in one word.

You may return the answer in any order.

**Example 1**
```
Input: board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]
Output: ["oath","eat"]
```

**Example 2**
```
Input: board = [["a","b"],["c","d"]], words = ["abcb"]
Output: []
```

**Constraints**
- `1 <= rows, cols <= 12`
- `1 <= words.length <= 3 * 10^4`
- `1 <= words[i].length <= 10`
- Letters are lowercase English; `words` are distinct.
