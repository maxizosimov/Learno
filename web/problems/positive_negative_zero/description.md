Return `"positive"`, `"negative"` or `"zero"` for the number `n`.

**Example 1**
```
Input: n = 5
Output: "positive"
```

**Example 2**
```
Input: n = -2
Output: "negative"
```

**Example 3**
```
Input: n = 0
Output: "zero"
```

<details open>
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
