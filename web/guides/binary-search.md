# Binary Search

Guess a number between 1 and 100, and I say "higher" or "lower". You'd start with 50, because each answer then removes half. That's binary search.

## The core idea

Don't think "find the number". Think: **there's a line where the answer switches from no to yes. Find the line.**

```text
no  no  no  yes  yes  yes
             ^ the first yes
```

Say a new version broke the app. Versions before it work, all later ones are broken. Which one was first?

```python
def first_yes(low, high, is_yes):
    while low < high:
        mid = (low + high) // 2
        if is_yes(mid):
            high = mid        # mid could be the first one, keep it
        else:
            low = mid + 1     # mid is a no, so it's after mid
    return low

print(first_yes(1, 100, lambda version: version >= 37))  # 37
```

If this pattern sits, you can solve nearly all of them: only `is_yes` changes.

## Why it's so fast

Each step halves what's left. A million items take 20 steps, and a billion take 30. That's `O(log n)`.

## Searching for an answer

There doesn't have to be a list. If you can **check** a guess, and every bigger guess works too, search the guesses. How wide must a page be so that this text fits on 3 lines?

```python
def lines_needed(words, width):
    lines, used = 1, 0
    for w in words:
        if used and used + 1 + len(w) > width:
            lines, used = lines + 1, 0
        used += len(w) + (1 if used else 0)
    return lines

words = "the cat sat on the old mat".split()
longest = max(len(w) for w in words)
print(first_yes(longest, 100, lambda width: lines_needed(words, width) <= 3))  # 10
```

If width 10 works, 11 works too. No, no, no, yes, yes: there's the line.

## How to recognise it

- The data is sorted, or was sorted and then rotated
- "In `O(log n)`"
- "The smallest … so that …" or "the largest … that still …"

## Common mistakes

- An endless loop. With `low < high` and `high = mid`, you need `low = mid + 1`. Try it with two items.
- Leaving the answer out of the range at the start. If "nothing fits" is possible, let `high` be one past the end.
- Checking for equality first. Find the line, then look whether it's the item you wanted.

Python has this built in as `bisect`. Know it, but be able to write it yourself.

## Read more

- [USACO Guide: binary search](https://usaco.guide/silver/binary-search)
- [CP-Algorithms: binary search](https://cp-algorithms.com/num_methods/binary_search.html)
- [Python reference: bisect](https://docs.python.org/3/library/bisect.html)
