# Sliding Window

You look at a stretch of neighbours through a window. When it moves, you **update** what you know instead of adding everything up again.

## The core idea

What was the warmest stretch of 3 days? Going from one stretch to the next, one day comes in and one goes out:

```python
def warmest(temps, days):
    total = sum(temps[:days])
    best = total
    for i in range(days, len(temps)):
        total += temps[i] - temps[i - days]
        best = max(best, total)
    return best

print(warmest([10, 14, 12, 20, 9], 3))  # 46
```

```text
[10 14 12] 20  9     36
 10[14 12 20] 9      36 + 20 - 10 = 46
 10 14[12 20  9]     46 +  9 - 14 = 41
```

## A window that grows and shrinks

Often the size isn't given; there's a rule instead. The right side always moves on. The left side follows only when the rule is broken. Here: how many songs in a row fit into 10 minutes?

```python
def most_songs(minutes, limit):
    left = total = best = 0
    for right in range(len(minutes)):
        total += minutes[right]           # let one in
        while total > limit:              # too much: let some out
            total -= minutes[left]
            left += 1
        best = max(best, right - left + 1)
    return best

print(most_songs([4, 3, 5, 2, 2, 6], 10))  # 3
```

Learn this skeleton. What changes from question to question is only **what you keep** (a sum, a count of letters, a set) and **the rule**.

## How to recognise it

- "Substring", "subarray", "in a row", "consecutive"
- "Longest", "shortest" or "most" with a condition
- If a window breaks the rule, every bigger window around it does too

That last point is the test for whether it works. With negative numbers a sum can get smaller again, so this doesn't work. Use running totals with a dictionary instead.

## What it costs

`O(n)`. The `while` inside the `for` looks slow, but `left` only ever moves forward, at most `n` steps in all.

## Common mistakes

- The length is `right - left + 1`, not `right - left`.
- Using `if` where you need `while`: sometimes several items have to go.
- Measuring at the wrong moment. For the *longest*, measure when the rule holds again. For the *shortest*, measure while you're shrinking.
- With counts in a dictionary: remove a key when its count reaches 0, or `len` is wrong.

## Read more

- [USACO Guide: two pointers and windows](https://usaco.guide/silver/two-pointers)
