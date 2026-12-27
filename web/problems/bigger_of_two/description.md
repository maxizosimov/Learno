Return the bigger of two numbers. Write it with an `if`, without `max`.

**Example 1**
```
Input: a = 3, b = 8
Output: 8
```

**Example 2**
```
Input: a = 5, b = 2
Output: 5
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
