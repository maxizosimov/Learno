Finish the class. `click()` adds one, and `count()` returns how often it was clicked.

**Example 1**
```
Input:
["Clicker","click","click","count"]
[[],[],[],[]]
Output:
[null,null,null,2]
```

**Example 2**
```
Input:
["Clicker","count"]
[[],[]]
Output:
[null,0]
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
