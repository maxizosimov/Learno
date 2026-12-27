# Nested Loops

A loop inside a loop. The idea is simple, but it's easy to lose track, so go slowly here.

## The core idea

Think of a clock. For every hour, the minute hand goes all the way round.

```python
for hour in range(2):
    for minute in range(3):
        print(hour, minute)
```

```text
0 0
0 1
0 2     the inner loop finished, now the outer one takes a step
1 0     and the inner loop starts again from the beginning
1 1
1 2
```

Two rounds outside times three inside makes six lines.

## Grids

A grid is a list of rows:

```python
grid = [
    [1, 2, 3],
    [4, 5, 6],
]
print(grid[1])     # [4, 5, 6]
print(grid[1][2])  # 6
```

It's always **row first, then column**. `grid[r]` is a whole row, and `[c]` picks one cell from it.

## Where does the variable go?

This decides what you're working out:

```python
lengths = [["aa", "b"], ["cccc"]]
total = 0                   # outside both: for the whole grid
for row in lengths:
    widest = 0              # between them: starts again for each row
    for word in row:
        total += len(word)
        widest = max(widest, len(word))
    print(widest)           # 2, then 4
print(total)  # 7
```

## Every pair once

To compare each item with every *later* item, start the inner loop one further than the outer one:

```python
people = ["ana", "bo", "cy"]
for i in range(len(people)):
    for j in range(i + 1, len(people)):
        print(people[i], people[j])   # ana bo, ana cy, bo cy
```

Starting at `i + 1` means nobody is paired with themselves, and no pair appears twice.

## Neighbours in a grid

Instead of writing four `if`s, list the four directions and check that you stay on the grid:

```python
r, c = 0, 0
for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
    if 0 <= r + dr < 2 and 0 <= c + dc < 3:
        print(grid[r + dr][c + dc])   # 4, then 2
```

## What it costs

With 1,000 items, two loops inside each other make about 1,000,000 rounds. That's fine. With 100,000 items it's 10,000,000,000, and you would wait for an hour. Many interview questions are about getting rid of the inner loop.

## Common mistakes

- Using `i` for both loops.
- `[[0] * 3] * 2` makes one row and shows it twice, so changing one changes both. Write `[[0] * 3 for _ in range(2)]`.
- Mixing up `len(grid)`, the number of rows, and `len(grid[0])`, the number of columns.

## Read more

- [Python Tutor](https://pythontutor.com/): watching both loop variables helps more than any text
- [Python tutorial: loops](https://docs.python.org/3/tutorial/controlflow.html)
