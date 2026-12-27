# Strings

A string is a row of characters. Most of what you know about lists works here too, with one big difference: you can't change a string, only make a new one.

## Positions

```text
 p   y   t   h   o   n
 0   1   2   3   4   5
-6  -5  -4  -3  -2  -1
```

```python
word = "python"
print(word[0])    # p
print(word[-1])   # n
print(word[2:5])  # tho
print(word[3:])   # hon
```

In `word[2:5]`, position 2 is included and position 5 isn't. So the length is `5 - 2 = 3`.

## Building a new string

```python
masked = ""
for c in "room 42":
    if c.isdigit():
        masked = masked + "#"
    else:
        masked = masked + c
print(masked)  # room ##
```

For long texts, collect the pieces in a list and join them at the end. That's much faster, because every `+` copies the whole text again:

```python
parts = []
for c in "abc":
    parts.append(c + c)
print("".join(parts))  # aabbcc
```

## Words and characters

```python
print("a big dog".split())        # ['a', 'big', 'dog']
print("-".join(["2024", "05"]))   # 2024-05
print("Dog".lower())              # dog
print("  hi ".strip())            # hi
print(ord("b") - ord("a"))        # 1
```

`ord` gives a character's number. Letters are numbered in order, so `ord(c) - ord("a")` tells you which letter of the alphabet `c` is, counting from 0.

## Common mistakes

- `word[0] = "P"` gives a `TypeError`. Write `"P" + word[1:]`.
- `word.upper()` doesn't change `word`. Store the result: `word = word.upper()`.
- `"5" + 1` fails. Turn the text into a number with `int("5")`, or the number into text with `str(1)`.
- Forgetting the empty string. What should your function do with `""`?

## Read more

- [Automate the Boring Stuff: text](https://automatetheboringstuff.com/3e/chapter8.html)
- [Python reference: everything strings can do](https://docs.python.org/3/library/stdtypes.html)
