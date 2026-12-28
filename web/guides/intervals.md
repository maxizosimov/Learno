# Intervals

Meetings, bookings, shifts: something with a start and an end. Nearly all of these questions start with the same move: **sort**.

## When do two overlap?

It's easier to say when they *don't*: one ends before the other starts.

```text
apart:     a ----      or        ---- a
           b      ----     ----       b
```

Turn that around and you have the test:

```python
def overlap(a, b):
    return a[0] < b[1] and b[0] < a[1]

print(overlap((1, 5), (4, 8)))  # True
print(overlap((1, 4), (4, 8)))  # False
```

Do two that only touch count as overlapping? Read the question, because that decides between `<` and `<=`.

## Why sorting helps

Without order, you'd compare everyone with everyone. Sorted by start, you walk along the timeline and only need to remember **the latest end so far**. Here's how long a room stands empty between bookings:

```python
def empty_time(bookings):
    empty = 0
    end = None
    for start, stop in sorted(bookings):
        if end is not None and start > end:
            empty += start - end
        end = stop if end is None else max(end, stop)
    return empty

print(empty_time([(9, 10), (13, 15), (9, 12), (16, 17)]))  # 2
```

```text
 9--10
 9--------12
             13----15
                       16--17
empty:      12-13    15-16
```

Note the `max`. The booking `9–12` goes on longer than the one before it, but a later one could just as well end *earlier*.

## Sort by start or by end?

- **By start** to join things together or to find gaps.
- **By end** to fit in as many as possible: whatever finishes first leaves the most room.

## How many at once?

Turn every interval into two events, `+1` at the start and `-1` at the end, and walk through them in order of time:

```python
events = []
for start, stop in [(1, 4), (2, 6), (5, 7)]:
    events += [(start, 1), (stop, -1)]
now = most = 0
for _, change in sorted(events):
    now += change
    most = max(most, now)
print(most)  # 2
```

At the same time, `-1` sorts before `+1`. So someone leaves before the next one arrives.

## What it costs

`O(n log n)` for sorting, then one walk.

## Common mistakes

- Forgetting `max` when joining, so a long interval gets cut short.
- Forgetting the last one after the loop.
- `<` versus `<=` when they touch.

## Read more

- [Python guide: sorting by any rule](https://docs.python.org/3/howto/sorting.html)
- [USACO Guide: greedy algorithms](https://usaco.guide/bronze/intro-greedy)
