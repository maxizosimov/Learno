The lists are equally long. Return one list that takes turns: first of `a`, first of `b`, second of `a`, and so on.

**Example 1**
```
Input: a = [1,2], b = [8,9]
Output: [1,8,2,9]
```

**Example 2**
```
Input: a = [1], b = [2]
Output: [1,2]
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
