Return a list with the sum of each column. The grid has at least one row. Here the outer loop goes over the columns.

**Example 1**
```
Input: grid = [[1,2],[3,4]]
Output: [4,6]
```

**Example 2**
```
Input: grid = [[5,6,7]]
Output: [5,6,7]
```

<details>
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
