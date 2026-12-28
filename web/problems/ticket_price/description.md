Children under 5 pay 0, children from 5 to 17 pay 6, people of 65 or older pay 8, and everyone else pays 12. Return the price for `age`.

**Example 1**
```
Input: age = 3
Output: 0
```

**Example 2**
```
Input: age = 10
Output: 6
```

**Example 3**
```
Input: age = 30
Output: 12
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
