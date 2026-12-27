Three sides make a triangle when each side is shorter than the other two together. Return whether `a`, `b` and `c` do.

**Example 1**
```
Input: a = 3, b = 4, c = 5
Output: true
```

**Example 2**
```
Input: a = 1, b = 2, c = 8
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
