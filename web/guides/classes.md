# Classes

A class describes a kind of thing: what it knows, and what it can do. You need it for linked lists and trees, where every element is a small object that knows its neighbours.

## The core idea

```python
class Account:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

a = Account("ana")
b = Account("bo")
a.deposit(50)
print(a.balance)  # 50
print(b.balance)  # 0
```

`Account` is the plan, like a form with empty fields. `a` and `b` are two filled-in forms. Each has its own balance.

## What is self?

`self` is "this one here". When you write `a.deposit(50)`, Python calls `deposit` with `self` set to `a`. So `self.balance` is the balance of `a`.

- `self.balance` stays with the object.
- `balance` without `self` is an ordinary variable that is gone when the method ends.

## Objects that point to objects

An object can hold another object. This one idea is all there is to a linked list:

```python
class Wagon:
    def __init__(self, load):
        self.load = load
        self.next = None

first = Wagon("coal")
first.next = Wagon("wood")
print(first.next.load)  # wood
print(first.next.next)  # None
```

```text
[coal | next]---->[wood | next]----> None
```

`first.next` doesn't contain a copy of the second wagon. It's an arrow to it.

## Common mistakes

- Forgetting `self` as the first argument, or in front of a name.
- `AttributeError: 'NoneType' object has no attribute 'load'` means you followed an arrow that points to nothing. Check for `None` first.
- Setting a list as a shared default outside `__init__`. Then all objects use the same one.

## Read more

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Python Tutor](https://pythontutor.com/): it draws the arrows between objects
