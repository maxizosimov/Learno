Give every word a capital first letter. Words are separated by one space. Don't use `.title`.

**Example 1**
```
Input: text = "the big cat"
Output: "The Big Cat"
```

**Example 2**
```
Input: text = "hi"
Output: "Hi"
```

<details>
<summary>Reminder: strings</summary>

A string is text. You can loop over its letters just like a list.

```python
word = "cat"
word[0]            # "c", the first letter
word[-1]           # "t", the last letter
word[1:3]          # "at": from position 1 up to, not including, 3
len(word)          # 3
word + "s"         # "cats"

for letter in word:
    print(letter)
```

- Strings can't be changed. Build a new one by starting with `""` and adding to it.
- Useful: `word.upper()`, `word.lower()`, `"a b".split()` gives `["a", "b"]`, and `"-".join(["a", "b"])` gives `"a-b"`.
- `"a" in word` is `True` or `False`.

</details>
