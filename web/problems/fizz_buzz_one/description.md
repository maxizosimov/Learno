Return `"FizzBuzz"` if `n` divides evenly by both 3 and 5, `"Fizz"` if only by 3, `"Buzz"` if only by 5, and `"none"` otherwise.

**Example 1**
```
Input: n = 9
Output: "Fizz"
```

**Example 2**
```
Input: n = 10
Output: "Buzz"
```

**Example 3**
```
Input: n = 15
Output: "FizzBuzz"
```

**Example 4**
```
Input: n = 7
Output: "none"
```

<details>
<summary>Reminder: if statements</summary>

An `if` runs its indented lines only when something is true. `elif` tries another test, and `else` catches the rest.

```python
def water(temperature):
    if temperature <= 0:
        return "ice"
    elif temperature < 100:
        return "liquid"
    else:
        return "steam"
```

- Compare with `==`, `!=`, `<`, `<=`, `>`, `>=`. One `=` stores a value, two compare.
- Combine tests with `and`, `or` and `not`.
- True and false are written `True` and `False` in Python.

</details>
