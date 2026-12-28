`nums` goes from small to big. Return a new list with `value` added in the right place. Don't use `sort`.

**Example 1**
```
Input: nums = [1,3,5], value = 4
Output: [1,3,4,5]
```

**Example 2**
```
Input: nums = [2,3], value = 1
Output: [1,2,3]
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
