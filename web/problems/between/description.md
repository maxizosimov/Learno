Return `True` if `n` lies between `low` and `high`, counting both ends.

**Example 1**
```
Input: n = 5, low = 1, high = 10
Output: true
```

**Example 2**
```
Input: n = 11, low = 1, high = 10
Output: false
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
