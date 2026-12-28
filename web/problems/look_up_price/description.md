Return the price of `item`, or `-1` if it isn't in the dictionary.

**Example 1**
```
Input: prices = {"tea":3,"cake":5}, item = "cake"
Output: 5
```

**Example 2**
```
Input: prices = {"tea":3}, item = "soup"
Output: -1
```

<details open>
<summary>Reminder: dictionaries & sets</summary>

A dictionary stores a value under a key. A set only remembers what it has seen, once.

```python
ages = {"ana": 30}
ages["bo"] = 25          # add or replace
ages["ana"]              # 30
ages.get("cy", 0)        # 0, because "cy" isn't there
"bo" in ages             # True

for name, age in ages.items():
    print(name, age)

seen = set()
seen.add(5)
5 in seen                # True
```

- `ages["cy"]` gives a `KeyError` if the key is missing. Test with `in` first, or use `.get`.
- Looking something up in a dictionary or set is quick, however big it is.

</details>
