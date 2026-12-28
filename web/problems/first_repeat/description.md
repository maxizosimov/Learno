Go through the list from the start and return the first number you have already seen. Return `-1` if there is none.

**Example 1**
```
Input: nums = [3,5,3,5]
Output: 3
```

**Example 2**
```
Input: nums = [1,2]
Output: -1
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
