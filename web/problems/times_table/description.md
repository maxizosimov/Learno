Return a list with the first ten multiples of `n`: `n * 1`, `n * 2`, up to `n * 10`.

**Example 1**
```
Input: n = 3
Output: [3,6,9,12,15,18,21,24,27,30]
```

**Example 2**
```
Input: n = 10
Output: [10,20,30,40,50,60,70,80,90,100]
```

<details>
<summary>Reminder: for loops</summary>

A `for` loop runs its indented lines once for each item.

```python
for fruit in ["apple", "pear"]:
    print(fruit)      # apple, then pear

for i in range(3):
    print(i)          # 0, 1, 2

for i in range(5, 8):
    print(i)          # 5, 6, 7: the end isn't included
```

- `range(start, stop, step)` can count in steps: `range(0, 10, 5)` gives `0, 5`. A step of `-1` counts down.
- To remember something between rounds, make a variable **before** the loop and change it **inside**.
- Put `return` after the loop, not inside it, unless you want to stop early.
- Not sure what happens? Put a `print` in the loop and press Run.

</details>
