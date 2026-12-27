Return `"A"` for 90 or more, `"B"` for 80 or more, `"C"` for 70 or more and `"F"` below that. The order of your tests matters.

**Example 1**
```
Input: score = 95
Output: "A"
```

**Example 2**
```
Input: score = 83
Output: "B"
```

**Example 3**
```
Input: score = 12
Output: "F"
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
