# Backtracking

Try something. If it leads nowhere, undo it and try the next. It's how you'd get through a maze: at a dead end, you go back to the last junction.

## The core idea

What can you order for exactly 7 euros, each dish at most once?

```python
def orders(menu, money):
    found = []
    chosen = []

    def go(i, left):
        if left == 0:
            found.append(chosen[:])      # keep a copy
            return
        if i == len(menu) or left < 0:
            return                       # dead end
        name, price = menu[i]
        chosen.append(name)              # 1. choose
        go(i + 1, left - price)          # 2. go on
        chosen.pop()                     # 3. undo
        go(i + 1, left)                  # and without this dish

    go(0, money)
    return found

print(orders([("soup", 3), ("tea", 2), ("roll", 2), ("pasta", 5)], 7))  # [['soup', 'tea', 'roll'], ['tea', 'pasta'], ['roll', 'pasta']]
```

**Choose, go on, undo.** These three lines are the heart of every backtracking solution. After `go` comes back, everything has to look exactly as it did before.

## Draw the choices

```text
soup?
├─ yes: tea?
│       ├─ yes: roll? ...
│       └─ no:  roll? ...
└─ no:  tea?
        ├─ yes: ...
        └─ no:  ...
```

Before you write code, answer three questions:

1. What do I decide at each step?
2. When am I done?
3. When is it already hopeless?

The third is called **pruning**. In the example it's `left < 0`. The earlier you stop, the more you save.

## Two ways to split the choices

- **Yes or no** for each item, as above.
- **Which one next?** A loop over the options, with a recursive call inside. Good when the order matters or when you fill places one by one.

## How to recognise it

- "All possible …", "every combination", "find a way to place …"
- The input is small, often no more than 10 to 20
- You need the solutions themselves. If only the *number* or the *best* is asked for, think of dynamic programming.

## What it costs

A lot. Yes or no for 20 items gives about 1,000,000 combinations, and 10 items have 3,628,800 orders. That's fine here, because the question asks for all of them.

## Common mistakes

- `found.append(chosen)` without a copy. In the end, all results are the same empty list.
- Forgetting to undo, or not undoing on every way out.
- The same result several times because the input has duplicates. Sort first, then skip an option that equals the one you just tried at the same place.

## Read more

- [USACO Guide: complete search with recursion](https://usaco.guide/bronze/complete-rec)
- [VisuAlgo: recursion trees](https://visualgo.net/en/recursion)
