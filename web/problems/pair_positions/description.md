Exactly one pair of numbers adds up to `target`. Return their positions, smaller first. Go through the list only **once**, and remember in a dictionary where you saw each number.

**Example 1**
```
Input: nums = [4,1,9], target = 10
Output: [1,2]
```

**Example 2**
```
Input: nums = [3,3], target = 6
Output: [0,1]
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
