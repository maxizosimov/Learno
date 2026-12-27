# Putting It Together

You know the pieces. The hard part is going from a page of text to the first line of code. This is a skill of its own, and it has steps.

## 1. Say it in your own words

What goes in? What comes out? If you can't say it in one sentence, read it again.

## 2. Solve one example by hand

Take a small example and solve it on paper. Watch what you actually do. Say the task is: *how many times does the direction change on this walk: up, up, down, up?*

You look at each step and compare it with the one before. Up, up: same. Up, down: a change. Down, up: a change. So 2.

## 3. Name what you remember

While doing that, you kept two things in your head: **the previous step** and **the number of changes**. Those are your variables. What you did for each step is your loop.

```python
def changes(steps):
    count = 0
    for i in range(1, len(steps)):
        if steps[i] != steps[i - 1]:
            count += 1
    return count

print(changes(["up", "up", "down", "up"]))  # 2
```

## 4. Test it before you submit

Try an empty input, a single item, all items the same, and one normal case. Work out the right answer *before* you run it.

## 5. Stuck? Make it smaller

- Solve it for a list of one item, then two. What did you have to add?
- Write the slow, obvious version first. A slow answer that works is a good start.
- Write the steps as comments, then fill in the code under each one.
- Can't get further after 20 minutes? Press Move on. It comes back in three days, and it's often easier then.

## When the answer is wrong

1. Take the smallest failing test.
2. Write down what each variable should be after each round.
3. Print what they really are.
4. The first difference is the bug.

## Read more

- [Automate the Boring Stuff: debugging](https://automatetheboringstuff.com/3e/chapter5.html)
- [USACO Guide: trying everything first](https://usaco.guide/bronze/complete-rec)
