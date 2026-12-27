A year is a leap year if it divides evenly by 4. The exception: years that divide by 100 are not, unless they also divide by 400. Return whether `year` is a leap year.

**Example 1**
```
Input: year = 2024
Output: true
```

**Example 2**
```
Input: year = 2023
Output: false
```

**Example 3**
```
Input: year = 1900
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
