# 1-D Dynamic Programming

A big name for a simple idea: **solve small versions first, write down the answers, and use them for the bigger ones.** If recursion isn't solid yet, go back to it first.

## The core idea

A bus ticket costs 3 for one day or 7 for three days in a row. What's the cheapest way to cover 5 days?

Look only at the **last** ticket. It was either a day ticket, and before it 4 days were covered. Or it was a three-day ticket, and before it 2 days were covered. Take the cheaper one:

```text
cost(5) = min(cost(4) + 3, cost(2) + 7)
```

That's the whole trick: *what was the last decision?*

## Step 1: write it as recursion

```python
from functools import cache

@cache
def cost(days):
    if days <= 0:
        return 0
    return min(cost(days - 1) + 3, cost(days - 3) + 7)

print(cost(5))  # 13
```

Without `@cache` it would work out the same days again and again. With it, each one is worked out once. **You're already done.** This is a full solution.

## Step 2: turn it into a table

The same thing from small to big, without recursion:

```python
def cost_table(days):
    best = [0] * (days + 1)
    for d in range(1, days + 1):
        best[d] = min(best[d - 1] + 3, best[max(0, d - 3)] + 7)
    return best

print(cost_table(5))  # [0, 3, 6, 7, 10, 13]
```

## The recipe

1. **What does one entry mean?** Write a full sentence: "`best[d]` is the lowest cost to cover the first `d` days." If you can't, the rest won't work.
2. **What was the last decision?** This gives you the formula.
3. **Where does it start?** The smallest cases.
4. **In what order?** Whatever you need must already be there.
5. **Where's the answer?** The last entry, or the best of all of them.

## How to recognise it

- "How many ways", "the cheapest", "the longest", "is it possible"
- Each decision affects what you can do later, so greedy fails
- When you draw the recursion, the same calls show up again and again

## What it costs

Number of entries times the work for each one. Here that's `O(n)`.

## Common mistakes

- Starting with code instead of the sentence from step 1.
- Wrong starting values. For "the cheapest", *impossible* is `float("inf")`, not `0`.
- For "how many ways", doing nothing usually counts as **one** way, not zero.
- Filling in the table by hand helps more than staring at the formula. Do it for the first five entries.

## Read more

- [USACO Guide: introduction to DP](https://usaco.guide/gold/intro-dp)
- [CP-Algorithms: introduction to DP](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html)
