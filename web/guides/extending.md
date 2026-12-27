# Extending Code

Most real work isn't a blank page. It's a small change in code somebody else wrote, without breaking anything.

## Before you type

1. **Run the tests.** Now you know what works today.
2. **Find the closest thing that already exists.** If you're adding a "monthly" report, look at how "weekly" is done.
3. **Follow it from start to end.** Where does the input come in, where is it stored, where does it go out?
4. **Say what you'll change**, in one or two sentences.

## Fit in

Use the same names, the same way of handling errors, the same structure, even if you'd have done it differently. A reviewer should see what's new, not what you'd have preferred.

## Small steps

Add one thing, run the tests, then add the next. If something breaks, you know it was the last few lines.

## Adding a case without a mess

If the code already has a long row of `if kind == ...`, a table often makes room for new cases:

```python
fees = {"letter": 1, "parcel": 5}

def fee(kind, express=False):
    if kind not in fees:
        raise ValueError(f"unknown kind: {kind}")
    return fees[kind] * (2 if express else 1)

print(fee("parcel"))                # 5
print(fee("parcel", express=True))  # 10
```

`express=False` is the other useful trick: a new option with a default. Everyone who already calls `fee` gets exactly what they got before.

## Ask yourself

- What happens to old data that doesn't have the new field?
- What if the new value is missing, empty or wrong?
- Who else calls the function I'm changing? Search for its name.
- What should happen at the exact border: the last day, the full limit?

## Common mistakes

- Rewriting things that weren't part of the task.
- Copying a whole function to change one line.
- Only testing the new feature, not the old ones.
- Changing what a function returns without looking at who uses it.

## Read more

- [Refactoring Guru: signs that code needs tidying](https://refactoring.guru/refactoring/smells)
