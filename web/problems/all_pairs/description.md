Return a list of all pairs `[x, y]` with `x` from `a` and `y` from `b`. Go through `a` in order, and for each `x` through `b` in order.

**Example 1**
```
Input: a = [1,2], b = [8,9]
Output: [[1,8],[1,9],[2,8],[2,9]]
```

**Example 2**
```
Input: a = [1], b = [5,6,7]
Output: [[1,5],[1,6],[1,7]]
```

<details open>
<summary>Reminder: nested loops</summary>

A loop inside a loop: for **each** round of the outer loop, the inner loop runs **completely**.

```python
for shirt in ["red", "blue"]:
    for size in ["S", "L"]:
        print(shirt, size)
# red S, red L, blue S, blue L
```

A grid is a list of rows, and each row is a list:

```python
grid = [[1, 2, 3],
        [4, 5, 6]]
grid[1][0]       # 4: row 1, column 0
len(grid)        # 2 rows
len(grid[0])     # 3 columns
```

- A variable you set **between** the two `for` lines starts again for every row. One set **before** both keeps going.

</details>
