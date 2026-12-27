# Arrays & Hashing

Most first interview questions are about a list and one good question: **what should I remember while I walk through it?** A dictionary or set lets you look that up instantly.

## The core idea

Say a shop wants to know which customer came back first. The slow way compares everyone with everyone before them. The quick way remembers who has been in:

```python
def first_return(visitors):
    seen = set()
    for name in visitors:
        if name in seen:
            return name
        seen.add(name)
    return None

print(first_return(["ana", "bo", "cy", "bo", "ana"]))  # bo
```

One walk through the list, and one instant lookup per person. For 100,000 visitors that's 100,000 steps instead of billions.

## What to remember

- **Have I seen it?** A set.
- **How many?** A dictionary from item to count.
- **Where was it?** A dictionary from item to position.
- **Which ones belong together?** A dictionary from something they *share* to a list.
- **How much up to here?** A running total.

## Running totals

If you keep the total up to every position, the sum of any stretch is one subtraction:

```python
rain = [3, 0, 5, 2]
upto = [0]
for mm in rain:
    upto.append(upto[-1] + mm)
print(upto)               # [0, 3, 3, 8, 10]
print(upto[4] - upto[1])  # 7
```

That's the rain from position 1 to 3: everything up to the end, minus what came before.

## How to recognise it

- "Find a duplicate", "count", "group", "appears most often"
- You wrote a loop in a loop, and the inner one only *searches* for something
- The order doesn't matter, only what's in there

## What it costs

Time `O(n)`: one step per item. Memory `O(n)`: in the worst case you remember everything. You're buying speed with memory. Say that sentence in an interview.

## Common mistakes

- `x in some_list` inside a loop. That's a hidden second loop. Use a set.
- Adding the current item before checking. Then it finds itself.
- Sorting first when you don't need the order. It works, but costs more time.

## Read more

- [VisuAlgo: hash tables](https://visualgo.net/en/hashtable)
- [USACO Guide: prefix sums](https://usaco.guide/silver/prefix-sums)
