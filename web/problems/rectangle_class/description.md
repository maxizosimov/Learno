Store the width and height. `area()` returns the area, and `is_square()` returns whether both sides are equal.

**Example 1**
```
Input:
["Rectangle","area","is_square"]
[[2,3],[],[]]
Output:
[null,6,false]
```

**Example 2**
```
Input:
["Rectangle","is_square"]
[[4,4],[]]
Output:
[null,true]
```

<details open>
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
