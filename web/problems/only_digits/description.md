Return `True` if the text has at least one character and all of them are digits. Don't use `.isdigit`.

**Example 1**
```
Input: text = "123"
Output: true
```

**Example 2**
```
Input: text = "12a"
Output: false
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
