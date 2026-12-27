The playlist keeps songs in order. `add(song)` puts one at the end. `next()` removes the first song and returns it, or returns `""` if there is none.

**Example 1**
```
Input:
["Playlist","add","add","next"]
[[],["a"],["b"],[]]
Output:
[null,null,null,"a"]
```

**Example 2**
```
Input:
["Playlist","next"]
[[],[]]
Output:
[null,""]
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
