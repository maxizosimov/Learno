# For Loops

A loop repeats some lines so you don't have to write them again. If one topic deserves extra time, it's this one: almost every interview question has a loop.

## The core idea

```python
for color in ["red", "green", "blue"]:
    print(color)
```

Read it as: "for each color in this list, do the indented lines". Python puts `"red"` into `color` and runs the indented part, then does the same with `"green"`, then `"blue"`. After that it goes on below the loop.

## Counting with range

`range(4)` gives `0, 1, 2, 3`: four numbers, starting at 0. The end is never included.

```python
print(list(range(4)))         # [0, 1, 2, 3]
print(list(range(2, 6)))      # [2, 3, 4, 5]
print(list(range(10, 0, -5)))  # [10, 5]
```

Need the numbers 1 to n? That's `range(1, n + 1)`.

## Item or position?

```python
names = ["ana", "bo"]
for name in names:            # you only need the item
    print(name)
for i in range(len(names)):   # you also need the position
    print(i, names[i])
```

Use the first one unless you need to know *where* you are or want to look at a neighbour, such as `names[i - 1]`.

## Remembering something: before, during, after

Most loops that work something out have the same three parts:

1. **Before** the loop, make a variable with a starting value.
2. **During** the loop, change it.
3. **After** the loop, use it.

Here is how to find out how many letters a few words have together:

```python
words = ["to", "be", "free"]
letters = 0                    # before
for word in words:
    letters = letters + len(word)   # during
print(letters)  # 8
```

## Trace it by hand

When a loop confuses you, make a table with one row per round. This is the best habit you can build:

```text
round   word     letters after this round
start            0
1       "to"     2
2       "be"     4
3       "free"   8
```

If your table and your program disagree, put `print(word, letters)` inside the loop and look for the first row that differs. That's where the bug is.

## Which starting value?

- Adding or counting: `0`
- Multiplying: `1`
- Building a list: `[]`, and a text: `""`
- Finding the biggest: the **first item**, not `0`, because all numbers could be negative

## Common mistakes

- `return` indented too far. Inside the loop, it stops in the very first round.
- Setting the variable to `0` inside the loop, so it starts over every round.
- Forgetting the colon, or not indenting the line below it.
- Stopping one too early: `range(1, n)` leaves out `n`.

## Read more

- [Automate the Boring Stuff: loops](https://automatetheboringstuff.com/3e/chapter3.html)
- [Python tutorial: for and range](https://docs.python.org/3/tutorial/controlflow.html)
- [Python Tutor](https://pythontutor.com/): run your loop one step at a time
