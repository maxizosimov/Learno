The lists are equally long. Return a dictionary with each name as a key and the score at the same position as its value.

**Example 1**
```
Input: names = ["ana","bo"], scores = [7,9]
Output: {"ana":7,"bo":9}
```

**Example 2**
```
Input: names = ["cy"], scores = [0]
Output: {"cy":0}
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
