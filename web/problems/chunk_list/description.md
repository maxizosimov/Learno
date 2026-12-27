Cut the list into pieces of `size` items. The last piece may be shorter.

**Example 1**
```
Input: items = [1,2,3,4,5], size = 2
Output: [[1,2],[3,4],[5]]
```

**Example 2**
```
Input: items = [1,2], size = 5
Output: [[1,2]]
```

<details>
<summary>Reminder: lists</summary>

A list keeps items in order. Positions start at 0.

```python
pets = ["cat", "dog", "fish"]
pets[0]             # "cat"
pets[-1]            # "fish"
pets[1:]            # ["dog", "fish"]
pets.append("bird") # adds at the end
last = pets.pop()   # removes the last one and gives it to you
pets[0] = "cow"     # replaces an item
len(pets)           # how many there are
```

- The last position is `len(pets) - 1`. Going past it gives an `IndexError`.
- `for i, pet in enumerate(pets)` gives the position and the item together.
- `for a, b in zip(first, second)` walks through two lists side by side.

</details>
