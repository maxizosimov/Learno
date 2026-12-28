Return a dictionary with each first letter as a key and the list of words that start with it, in their original order.

**Example 1**
```
Input: words = ["ant","bee","ape"]
Output: {"a":["ant","ape"],"b":["bee"]}
```

**Example 2**
```
Input: words = ["cat"]
Output: {"c":["cat"]}
```

<details>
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
