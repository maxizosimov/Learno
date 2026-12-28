# 2-D Dynamic Programming

The same idea as in one dimension, but one number isn't enough to describe where you are. You need two, so the notes become a grid. Read 1-D first.

## The core idea

You walk through a field from the top left to the bottom right, only right or down, and collect apples. What's the most you can get?

Look at the last step again: you came from above or from the left.

```python
def most_apples(field):
    rows, cols = len(field), len(field[0])
    best = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            above = best[r - 1][c] if r > 0 else 0
            left = best[r][c - 1] if c > 0 else 0
            best[r][c] = field[r][c] + max(above, left)
    return best

for row in most_apples([[1, 0, 2], [4, 1, 0]]):
    print(row)   # [1, 1, 3], then [5, 6, 6]
```

`best[r][c]` is "the most apples on any way to this cell". Row by row, everything you need is already filled in.

## Which two numbers?

- **A grid**: row and column.
- **Two texts**: how much of the first and how much of the second you've used. `best[i][j]` is about the first `i` letters of one and the first `j` of the other.
- **Items and a limit**: how many items you've looked at, and how much room is left.
- **A stretch of one list**: where it starts and where it ends. Fill in short stretches first.

## Items and a limit

Remember the van from the greedy topic, where taking the best value per kilo went wrong? Now for every box: leave it, or take it.

```python
from functools import cache

boxes = [(6, 9), (5, 7), (5, 7)]     # weight, value

@cache
def value(i, room):
    if i == len(boxes):
        return 0
    weight, worth = boxes[i]
    best = value(i + 1, room)                                  # leave it
    if weight <= room:
        best = max(best, worth + value(i + 1, room - weight))  # take it
    return best

print(value(0, 10))  # 14
```

As before, the recursion with `@cache` is a full solution. Write that first, and make it a table only if you need to.

## How to recognise it

- Two texts: "turn one into the other", "what do they share"
- Choose items under a limit
- Ways through a grid

## What it costs

The size of the grid times the work per cell. For two texts of length `n` and `m` that's `O(n · m)`. If you only ever look at the row above, you only need to keep two rows.

## Common mistakes

- `[[0] * cols] * rows` makes the same row several times. Use `[[0] * cols for _ in range(rows)]`.
- With "the first `i` letters", the last one is at position `i - 1`. Make the table one bigger, with row 0 for the empty text.
- Leaving out the first row and column, or filling them wrongly.

## Read more

- [USACO Guide: introduction to DP](https://usaco.guide/gold/intro-dp)
- [CP-Algorithms: introduction to DP](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html)
