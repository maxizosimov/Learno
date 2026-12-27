# Recursion

A function that calls itself. It feels like magic until you stop trying to follow every call at once.

## The core idea

You're in a long queue and want to know your place. You can't see the front, so you ask the person before you, who asks the person before them. The first person says "I'm number 1". The answers come back, each one adding 1.

Every recursive function has these two parts:

1. **The smallest case**, where you know the answer. ("I'm number 1.")
2. **A step** that uses the answer to a smaller question. ("Yours plus 1.")

```python
def stars(n):
    if n == 0:                 # the smallest case
        return ""
    return "*" + stars(n - 1)  # one star, plus the answer for one less

print(stars(3))  # ***
```

## What Python does

```text
stars(3) = "*" + stars(2)
                 stars(2) = "*" + stars(1)
                                  stars(1) = "*" + stars(0)
                                                   stars(0) = ""
                                  stars(1) = "*"
                 stars(2) = "**"
stars(3) = "***"
```

Every call waits for the one below it, with its own `n`. The waiting calls are piled up on the **call stack**.

## How to write one

Don't follow the calls down. Pretend the function already works for smaller inputs, and ask only: *if someone gives me the answer for the smaller input, what do I add?*

Say you want to count how often you can fold a strip of paper of length `n` in half before it's shorter than 2:

```python
def folds(n):
    if n < 2:
        return 0
    return 1 + folds(n / 2)

print(folds(8))  # 3
```

## Two calls

When a function calls itself twice, the calls form a tree. That's exactly what you need for real trees: solve the left side, solve the right side, combine.

It can also get slow. If the same question is asked again and again, store the answers:

```python
from functools import cache

@cache
def paths(n):
    if n < 3:
        return n
    return paths(n - 1) + paths(n - 3)

print(paths(50))  # 140165471
```

## Common mistakes

- No smallest case, or one you jump over: `RecursionError`.
- Forgetting `return` before the recursive call. Then the answer gets lost on its way back.
- Not making the input smaller.

## Read more

- [VisuAlgo: watch the call tree grow](https://visualgo.net/en/recursion)
- [USACO Guide: complete search with recursion](https://usaco.guide/bronze/complete-rec)
