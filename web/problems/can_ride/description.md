A ride is open to people who are at least 120 cm tall **or** come with an adult. Return whether this person may ride.

**Example 1**
```
Input: height = 130, with_adult = false
Output: true
```

**Example 2**
```
Input: height = 110, with_adult = true
Output: true
```

**Example 3**
```
Input: height = 110, with_adult = false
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
