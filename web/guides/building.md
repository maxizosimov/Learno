# Building Small Programs

A page of requirements and an empty file. The trick is to have something that works after ten minutes, and to improve it from there.

## 1. Sort the requirements

Read everything once. Then make three lists: what it must do, what it must refuse, and what isn't clear. In an interview, ask about the third list. On your own, decide and write it down.

## 2. Start with the data

What do you have to remember? Pick the structure that makes the most common question quick. For a small lending library, that question is "who has this book?":

```python
class Library:
    def __init__(self):
        self.borrower = {}          # book -> person

    def lend(self, book, person):
        if book in self.borrower:
            raise ValueError(f"{book} is already out")
        self.borrower[book] = person

    def bring_back(self, book):
        self.borrower.pop(book, None)

shelf = Library()
shelf.lend("Dune", "ana")
print(shelf.borrower)  # {'Dune': 'ana'}
```

If the data fits well, the code around it gets short.

## 3. One thin line through everything

Build the simplest case from start to end first. One book, one person, no special cases. Run it. Then add the next requirement.

## 4. Keep the parts apart

- **Rules** (is this allowed?) in functions that don't print or read anything. Those are easy to test.
- **Input and output** around them.
- **Time and chance** passed in from outside: `def is_late(due, today)` can be tested, but a function that asks for today's date itself can't.

## 5. Refuse clearly

Check input where it comes in, and say what's wrong and with which value. Check **before** you change anything, so nothing is left half done.

## 6. Watch the clock

After half the time, everything important should work. Three finished features count for more than five half-finished ones. Say what you'd do next.

## Common mistakes

- Planning for things nobody asked for.
- Storing the same fact in two places. One day they'll disagree.
- Running it for the first time after 100 lines.

## Read more

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Automate the Boring Stuff: debugging](https://automatetheboringstuff.com/3e/chapter5.html)
