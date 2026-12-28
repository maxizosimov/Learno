# If Statements

An `if` lets your program choose. Everything depends on a test that is either `True` or `False`.

## The core idea

```python
def size(cm):
    if cm < 160:
        return "small"
    elif cm < 180:
        return "medium"
    else:
        return "large"

print(size(150))  # small
print(size(170))  # medium
```

Python goes from top to bottom and takes the **first** test that is true. The others are skipped. So when you reach `elif cm < 180`, you already know that `cm` is at least 160.

## Order matters

Put the most specific test first. This version never says "gold", because everyone with 95 points also has more than 50:

```python
def wrong(points):
    if points > 50:
        return "silver"
    if points > 90:
        return "gold"

print(wrong(95))  # silver
```

## Combining tests

- `a and b`: both must be true.
- `a or b`: at least one must be true.
- `not a`: turns it around.

Each side needs its own complete test. `if day == "sat" or "sun"` is always true, because a non-empty text counts as true. Write `if day == "sat" or day == "sun"`, or shorter:

```python
day = "sun"
print(day in ["sat", "sun"])  # True
```

## Test the edges

Most bugs with `if` sit exactly on the border. If the rule says "18 or older", try 17, 18 and 19. Ask yourself every time: does this need `<` or `<=`?

## You can return the test itself

`if n > 0: return True, else: return False` is the same as:

```python
def is_positive(n):
    return n > 0

print(is_positive(3))  # True
```

## Read more

- [Automate the Boring Stuff: if-else and flow control](https://automatetheboringstuff.com/3e/chapter2.html)
- [Python tutorial: if statements](https://docs.python.org/3/tutorial/controlflow.html)
