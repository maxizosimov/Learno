Return a list for the numbers `1` to `n`. Put `"Fizz"` for numbers that divide by 3, `"Buzz"` for 5, `"FizzBuzz"` for both, and the number itself otherwise.

**Example 1**
```
Input: n = 5
Output: [1,2,"Fizz",4,"Buzz"]
```

**Example 2**
```
Input: n = 3
Output: [1,2,"Fizz"]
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
