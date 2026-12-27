# Debugging

Finding a bug isn't about being clever. It's about narrowing things down until there's only one place left.

## The method

1. **Make it happen again**, with the smallest input that still shows it.
2. **Say what you expected and what you got.** Be precise: "should be 3 items, got 2, the last one is missing".
3. **Guess one cause.** One.
4. **Check the guess** with a `print` or a small test, before you change anything.
5. **Fix the cause**, not what it looks like.
6. **Run everything again**, including what worked before.

## Cut it in half

Something goes wrong between the input and the output. Look in the middle: is the value still right there? Then the bug is after it. If not, it's before. In a chain of ten functions you find the place in three or four looks.

```python
def clean(names):
    return [n.strip().lower() for n in names]

def unique(names):
    return sorted(set(names))

raw = ["Ana ", "ana", "Bo"]
print(clean(raw))          # ['ana', 'ana', 'bo']
print(unique(clean(raw)))  # ['ana', 'bo']
```

## Reading code you don't know

Don't read from top to bottom. Start with the failing test. Which function does it call? What goes in, what should come out? Follow only that path, and skip the rest.

## The usual suspects

- **Off by one**: `<` instead of `<=`, `range(n)` instead of `range(n + 1)`.
- **Shared data**: two names for one list, or a default like `def f(items=[])`, which lives on between calls.
- **Changed while looping** over it.
- **The empty case**, `None`, zero, or a missing key. `if count:` is false for `0` as well.
- **Wrong unit**: seconds or milliseconds, cents or euros.
- **Order**: something is used before it was updated.
- **An error that's swallowed**: `except: pass`.

## In an interview

Think out loud: "I expect three here. I get two. So I'll look at where the list is built." Interviewers mainly want to see that you go about it calmly and in order. Changing lines at random until it works is the one thing that really counts against you.

## Read more

- [Julia Evans: a debugging manifesto](https://jvns.ca/blog/2022/12/08/a-debugging-manifesto/)
- [Python reference: the debugger](https://docs.python.org/3/library/pdb.html)
