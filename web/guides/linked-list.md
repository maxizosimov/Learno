# Linked List

A list where every item only knows the next one. There are no positions, just arrows. If classes still feel new, read that topic first.

## The core idea

```text
[3 | next]-->[8 | next]-->[5 | next]--> None
 head
```

```python
class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

head = Node(3, Node(8, Node(5)))

node = head
while node is not None:
    print(node.val)   # 3, then 8, then 5
    node = node.next
```

`node = node.next` means "go one further". It moves your finger and doesn't change the list. **Setting** `node.next = ...` moves an arrow and does change it.

## Changing arrows

To put something in after `node`, order matters:

```python
new = Node(4)
new.next = head.next   # 1. hold on to the rest
head.next = new        # 2. then connect
print(head.next.val, head.next.next.val)  # 4 8
```

Do step 2 first and nothing points to the rest any more: it's lost. So: **before you overwrite an arrow, save where it pointed.**

## The three tools

**A dummy in front.** The first node is a special case, because nothing points to it. Put an extra node in front and it isn't special any more:

```python
def without(head, unwanted):
    dummy = Node(0, head)
    node = dummy
    while node.next:
        if node.next.val == unwanted:
            node.next = node.next.next
        else:
            node = node.next
    return dummy.next

print(without(Node(1, Node(1, Node(2))), 1).val)  # 2
```

**Slow and fast.** One finger takes one step, the other two. When the fast one reaches the end, the slow one is in the middle. If the list runs in a circle, the fast one catches up with the slow one.

**A gap.** Start one finger `k` steps ahead. When it reaches the end, the other is `k` from the end.

## Always draw it

Draw three boxes with arrows. For each line of code, cross out an arrow and draw the new one. Nobody does this reliably in their head, not even in interviews.

## What it costs

Adding or removing at a node you have: instant. Finding the 500th item: 500 steps, because you have to walk.

## Common mistakes

- `'NoneType' object has no attribute 'next'`: you walked off the end. If you use `node.next.next`, check `node` *and* `node.next`.
- Returning `head` though the first node has changed. Return `dummy.next`.
- Leaving an old arrow in place, which makes a circle.

## Read more

- [VisuAlgo: linked lists, animated](https://visualgo.net/en/list)
- [Python Tutor](https://pythontutor.com/): draws the arrows while your code runs
