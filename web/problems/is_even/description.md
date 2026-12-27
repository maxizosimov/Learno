Return `True` if `n` is even, otherwise `False`. An even number leaves nothing over when you divide by 2.

**Example 1**
```
Input: n = 4
Output: true
```

**Example 2**
```
Input: n = 7
Output: false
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
