# Lists

A list keeps values in order. In interviews it's usually called an **array**.

## The core idea

Picture a row of numbered lockers, starting at 0:

```text
position    0     1     2     3
value      40    10    30    20
```

```python
nums = [40, 10, 30, 20]
print(nums[0])         # 40
print(nums[-1])        # 20
print(len(nums))       # 4
print(nums[1:3])       # [10, 30]
```

The last position is `len(nums) - 1`. `nums[4]` gives an `IndexError`, because there is no locker 4.

## What is quick and what is slow

- Reading or replacing `nums[i]` is instant, wherever `i` is.
- `append` and `pop()` at the end are instant.
- `insert(0, x)`, `pop(0)` and `x in nums` are slow for long lists, because Python has to move or check every item.

## Two names for one list

This surprises everyone once:

```python
a = [1, 2]
b = a
b.append(3)
print(a)  # [1, 2, 3]
c = a[:]
c.append(4)
print(a)  # [1, 2, 3]
```

`b = a` doesn't copy anything. Both names point to the same list. `a[:]` makes a real copy.

## Don't remove while looping

If you remove an item during a loop, everything after it moves up one place, and the loop skips the next item. Build a new list instead:

```python
kept = []
for n in [5, 0, 0, 7]:
    if n != 0:
        kept.append(n)
print(kept)  # [5, 7]
```

## Looking at neighbours

To compare items with the one before, start at position 1, so `i - 1` always exists:

```python
temps = [15, 18, 17]
for i in range(1, len(temps)):
    print(temps[i] - temps[i - 1])   # 3, then -1
```

## Common mistakes

- `nums = nums.append(4)`. `append` changes the list and returns `None`, so you lose the list. Just write `nums.append(4)`. The same goes for `sort`.
- Forgetting the empty list and the list with one item. Try both.

## Read more

- [Automate the Boring Stuff: lists](https://automatetheboringstuff.com/3e/chapter6.html)
- [Python tutorial: more on lists](https://docs.python.org/3/tutorial/datastructures.html)
