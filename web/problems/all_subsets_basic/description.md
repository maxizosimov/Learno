Return every way to choose items from the list, including none and all of them. For each choice, decide about the first item: with it or without it. All items are different.

You may return the answer in any order.

**Example 1**
```
Input: items = [1,2]
Output: [[],[1],[2],[1,2]]
```

**Example 2**
```
Input: items = [5]
Output: [[],[5]]
```

<details>
<summary>Reminder: recursion</summary>

A recursive function calls itself on something **smaller**, until it is so small that the answer is obvious. You need this for trees.

```python
def cheer(n):
    if n == 0:            # 1. the smallest case: stop
        return "Hooray!"
    return "Hip " + cheer(n - 1)   # 2. a smaller version of the same job

cheer(2)   # "Hip " + cheer(1)
           # "Hip " + "Hip " + cheer(0)
           # "Hip Hip Hooray!"
```

- Always write the smallest case first. Without it you get a `RecursionError`.
- Trust that the call on the smaller input gives the right answer, and only think about the one step on top.
- Don't forget the `return` in front of the recursive call.

</details>
