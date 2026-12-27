Build your first linked list. Each `Box` holds a value and the next box. `add(value)` puts a new box at the **front**. `values()` follows the chain from the front and returns the values as a list. The class `Box` is already there.

**Example 1**
```
Input:
["Chain","add","add","values"]
[[],[1],[2],[]]
Output:
[null,null,null,[2,1]]
```

**Example 2**
```
Input:
["Chain","values"]
[[],[]]
Output:
[null,[]]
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
