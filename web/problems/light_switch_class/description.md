A lamp has a brightness from 0 to `top` and starts at 0. `up()` and `down()` change it by one but never past the ends. `level()` returns it.

**Example 1**
```
Input:
["Dimmer","up","up","down","level"]
[[3],[],[],[],[]]
Output:
[null,null,null,null,1]
```

**Example 2**
```
Input:
["Dimmer","up","up","level"]
[[1],[],[],[]]
Output:
[null,null,null,1]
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
