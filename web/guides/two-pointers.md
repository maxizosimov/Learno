# Two Pointers

Two positions move through the data, and each step rules out something for good. That turns a loop in a loop into a single walk.

## The core idea

Say friends stand in line, sorted by height, and you want the two whose heights are closest to 300 cm together. Start with the shortest and the tallest:

```python
def closest_pair(heights, goal):
    left, right = 0, len(heights) - 1
    best = (heights[left], heights[right])
    while left < right:
        total = heights[left] + heights[right]
        if abs(total - goal) < abs(sum(best) - goal):
            best = (heights[left], heights[right])
        if total < goal:
            left += 1
        else:
            right -= 1
    return best

print(closest_pair([120, 135, 150, 170, 190], 300))  # (135, 170)
```

**Why can you move on safely?** If the total is too small, the shortest person is already paired with the tallest one left. No other partner could help them more. So they're out, and you never look at them again. This is the argument to say out loud in an interview.

## The two shapes

**From both ends**, towards the middle:

```text
[ 1  3  4  6  9 ]
  L           R
```

Good for sorted data, for pairs, and for comparing the front with the back.

**Both from the left**, one reading and one writing:

```python
letters = ["a", "-", "b", "-", "c"]
write = 0
for read in range(len(letters)):
    if letters[read] != "-":
        letters[write] = letters[read]
        write += 1
print(letters[:write])  # ['a', 'b', 'c']
```

Good for cleaning up a list without making a second one.

## How to recognise it

- The data is sorted, or you may sort it
- "Pair", "in place", "without extra memory"
- You compare something at the front with something at the back

## What it costs

Time `O(n)`, because every step moves a pointer and they never go back. Sorting first makes it `O(n log n)`. Memory `O(1)`.

## Common mistakes

- Using it on data that isn't sorted. Then "too small, so move left" isn't true.
- `<` or `<=`? Ask: may both pointers be on the same item?
- Not moving any pointer in one of the cases. That's an endless loop.

## Read more

- [USACO Guide: two pointers](https://usaco.guide/silver/two-pointers)
