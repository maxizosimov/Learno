# Dictionaries & Sets

A dictionary answers "what belongs to this?" and a set answers "have I seen this?". Both do it instantly, however much they hold. That makes them the most useful tools in interviews.

## The core idea

```python
phone = {"ana": 111, "bo": 222}
print(phone["ana"])        # 111
phone["cy"] = 333
print("cy" in phone)       # True
print(phone.get("dan", 0))  # 0
```

A list finds things by position. A dictionary finds them by **key**, here the name.

## Why it's fast

To find a name in a list, Python checks one item after another. A dictionary turns the key into a number, its *hash*, and uses it to go straight to the right place. It's like a coat check: with your ticket number, nobody has to look through all the coats. That's also why it's called a *hash map*.

## Counting

This is the pattern to know by heart. The first time you see something, there is no count yet, so start from 0:

```python
votes = ["tea", "milk", "tea"]
count = {}
for v in votes:
    count[v] = count.get(v, 0) + 1
print(count)  # {'tea': 2, 'milk': 1}
```

## Grouping

The same idea, with a list instead of a number:

```python
by_length = {}
for word in ["at", "sun", "to"]:
    if len(word) not in by_length:
        by_length[len(word)] = []
    by_length[len(word)].append(word)
print(by_length)  # {2: ['at', 'to'], 3: ['sun']}
```

## Sets

```python
seen = set()
seen.add("a")
seen.add("a")
print(len(seen))         # 1
print({1, 2} & {2, 3})   # {2}
```

A set keeps each value once and has no order. Note that `{}` is an empty *dictionary*. An empty set is `set()`.

## Which one do I need?

- Only "is it there?": a set.
- "How many?", "where?" or "which ones?": a dictionary.
- The order or the position matters: a list.

## Common mistakes

- `count["x"]` for a key that isn't there gives a `KeyError`. Use `.get` or check with `in`.
- Lists can't be keys, because they can change. Use a tuple: `(1, 2)`.
- Adding or removing keys while looping over the same dictionary.

## Read more

- [Automate the Boring Stuff: dictionaries](https://automatetheboringstuff.com/3e/chapter7.html)
- [VisuAlgo: how a hash table works](https://visualgo.net/en/hashtable)
