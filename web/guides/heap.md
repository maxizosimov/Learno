# Heap

A heap always hands you the **smallest** item, quickly, while new ones keep coming in. Think of an emergency room: not first come, first served, but most urgent first.

## The core idea

```python
import heapq

waiting = []
heapq.heappush(waiting, (3, "sprained ankle"))
heapq.heappush(waiting, (1, "chest pain"))
heapq.heappush(waiting, (2, "broken arm"))
print(heapq.heappop(waiting))  # (1, 'chest pain')
print(waiting[0])              # (2, 'broken arm')
```

It's an ordinary list that Python keeps in a special order. Only `waiting[0]` is certain to be the smallest. The rest is **not** sorted.

## Why not just sort?

If everything is there from the start and you need all of it, sort. A heap pays off when items come and go, or when you only need a few. Adding and removing take `O(log n)`: about 20 steps with a million items.

## Biggest first

Python's heap only knows smallest first. Store the negative:

```python
bids = [40, 95, 60]
heap = [-b for b in bids]
heapq.heapify(heap)
print(-heapq.heappop(heap))  # 95
```

## Keeping the best few

To keep the 3 biggest of a long stream, use a heap that never holds more than 3, with the **smallest** on top. It sounds backwards, but the smallest of your three is the one that has to go when something better comes in:

```python
top = []
for score in [50, 80, 20, 90, 70, 60]:
    heapq.heappush(top, score)
    if len(top) > 3:
        heapq.heappop(top)
print(sorted(top))  # [70, 80, 90]
```

With `n` items and the best `k`, that's `O(n log k)`, and you only store `k` items.

## Two more uses

- **Merging sorted lists**: put the first item of each in a heap, take the smallest, and add the next from the same list.
- **The middle of a stream**: two heaps, one for the lower half (biggest on top) and one for the upper half (smallest on top).

## How to recognise it

- "The k largest", "closest", "most frequent"
- "Always take the cheapest, earliest or shortest next"
- Events or tasks in order of time, with new ones appearing

## Common mistakes

- Reading the heap as if it were sorted.
- Pairs with the same first value: Python then compares the second one, and fails if it can't. Put a counter in between: `(priority, counter, thing)`.
- Forgetting the minus sign on the way in or out.

## Read more

- [Python reference: heapq](https://docs.python.org/3/library/heapq.html)
- [VisuAlgo: heaps, animated](https://visualgo.net/en/heap)
