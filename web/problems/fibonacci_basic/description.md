The sequence starts with 0 and 1, and every next number is the sum of the two before it: 0, 1, 1, 2, 3, 5 and so on. Return the number at position `n`, counting from 0. Here a function calls itself twice.

**Example 1**
```
Input: n = 5
Output: 5
```

**Example 2**
```
Input: n = 1
Output: 1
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
