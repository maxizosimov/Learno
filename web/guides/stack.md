# Stack

A stack is a pile of plates: you put one on top, and you take the top one off. **Last in, first out.** It's how a program remembers unfinished things.

## The core idea

In Python a list is a stack:

```python
stack = []
stack.append("a")
stack.append("b")
print(stack[-1])    # b
print(stack.pop())  # b
print(stack)        # ['a']
```

Think of a browser: every page goes on the pile, and Back takes the top one off.

```python
def current_page(actions):
    pages = ["home"]
    for action in actions:
        if action == "back":
            if len(pages) > 1:
                pages.pop()
        else:
            pages.append(action)
    return pages[-1]

print(current_page(["news", "sport", "back"]))  # news
```

## Why it fits nested things

In `a(b(c)d)`, the bracket that opened **last** has to close **first**. Whenever something inside must finish before the thing around it, use a stack.

## Waiting for something bigger

A second use looks different, but it's the same pile. Items wait on the stack until something settles them. Say people queue facing the front, and you want to know who can still see over everyone who came later:

```python
def still_visible(heights):
    stack = []
    for h in heights:
        while stack and stack[-1] <= h:
            stack.pop()
        stack.append(h)
    return stack

print(still_visible([170, 160, 180, 150, 165]))  # [180, 165]
```

```text
170          [170]
160          [170, 160]
180 is taller than both  [180]
150          [180, 150]
165 is taller than 150   [180, 165]
```

The stack always goes from big to small, so it's called a **monotonic stack**. It looks like a loop in a loop, but everyone is added once and removed at most once. So it's `O(n)`.

## How to recognise it

- Brackets, nested structures, undo, "the most recent one"
- "The next bigger" or "previous smaller" item
- You keep looking back at the item you handled last

## Common mistakes

- `stack[-1]` or `pop()` on an empty stack. Check `if stack` first.
- Forgetting what's left on the stack at the end. Often it means something.
- Storing values when you'll need positions. For "how far away?", put the index on the stack.

## Read more

- [VisuAlgo: lists, stacks and queues](https://visualgo.net/en/list)
- [Python tutorial: lists as stacks](https://docs.python.org/3/tutorial/datastructures.html)
