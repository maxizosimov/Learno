# Greedy

Take what looks best right now and never look back. The code is short. The hard part is knowing **whether that's allowed**.

## The core idea

You pack boxes into a van that carries 10 kg, and want as many boxes as possible. Take the lightest first:

```python
def most_boxes(weights, limit):
    count = 0
    for w in sorted(weights):
        if w > limit:
            break
        limit -= w
        count += 1
    return count

print(most_boxes([6, 2, 5, 3], 10))  # 3
```

## Why is that right?

The usual argument is an **exchange**: take any best packing that doesn't have the lightest box. Swap one of its boxes for the lightest. It still fits, and there are just as many boxes. So taking the lightest is never a mistake. Then the same argument works for what's left.

If you can't find such an argument, try to find a counterexample.

## When it goes wrong

Now you want the most **value**, not the most boxes:

```text
limit 10 kg
box A: 6 kg, worth 9     best value per kg
box B: 5 kg, worth 7
box C: 5 kg, worth 7
```

Greedy takes A for 9, and nothing else fits. B and C together are worth 14. One early choice blocked a better one. That's when you need dynamic programming.

## Typical moves

- **Sort first**, by the right thing: size, deadline, end time, difference.
- **Track how far you can get** while you walk through a list.
- **Take the biggest or smallest available**, with a heap.

## How to recognise it

- "The minimum number of …", "can you reach …", "the most … you can fit"
- After one choice, what's left is the same question, only smaller
- The input is so big that trying everything is hopeless

## In an interview

Say your rule in one sentence, test it on a nasty small example, and then say why swapping can't hurt. A greedy answer without a reason is just a guess.

## Common mistakes

- Sorting by the wrong thing. Try two or three candidates on small inputs.
- Trusting the given examples. They often fit the wrong rule too. Write a slow version that tries everything and compare.

## Read more

- [USACO Guide: greedy algorithms](https://usaco.guide/bronze/intro-greedy)
- [Python guide: sorting](https://docs.python.org/3/howto/sorting.html)
