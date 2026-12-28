`add(name, points)` gives a player points. `score(name)` returns a player's points, `0` for someone unknown. `best()` returns the highest score so far, or `0`.

**Example 1**
```
Input:
["Scoreboard","add","add","score","best"]
[[],["ana",5],["ana",2],["ana"],[]]
Output:
[null,null,null,7,7]
```

**Example 2**
```
Input:
["Scoreboard","score"]
[[],["bo"]]
Output:
[null,0]
```

<details>
<summary>Reminder: classes</summary>

A class is a plan for things that keep their own data. You need this for linked lists and trees.

```python
class Dog:
    def __init__(self, name):   # runs when you write Dog("Rex")
        self.name = name        # stored on this dog

    def rename(self, name):
        self.name = name

rex = Dog("Rex")
rex.rename("Max")
print(rex.name)                 # Max
```

- `self` is the object itself. Every method has it as its first argument, and you leave it out when you call.
- Anything you want to keep must go on `self`. A plain variable is gone when the method ends.

</details>
