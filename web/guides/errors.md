# Errors and Mistakes

Learno counts which kind of mistake stops you. Here's what each kind means and how to get out of it.

## How to read an error

Start at the **last** line: it says what went wrong. Then look one step up for the line number.

```text
Traceback (most recent call last):
  solution.py, line 4, in total
    count = count + prices[i]
IndexError: list index out of range
```

So: in line 4, `prices[i]` asked for a position that doesn't exist. Now you know which variable to print: `i`.

## Syntax errors

Python couldn't read your code, so nothing ran. Look at the marked line **and the one above it**.

- A missing `:` after `if`, `for`, `while` or `def`.
- A bracket or quote that never closes. Then the error often points to the next line.
- `IndentationError`: lines that belong together must start at the same column.
- `if x = 3` instead of `if x == 3`.

## Names and missing methods

- `NameError`: a typo, or you use the variable before it gets a value. `Count` and `count` are different names.
- `AttributeError: 'list' object has no attribute 'add'`: lists have `append`, sets have `add`.
- `'NoneType' object has no attribute ...`: a variable is `None`. Often a function forgot to `return`, or you wrote `nums = nums.sort()`.

## Mixed-up types

- `"3" + 4`: convert first, with `int("3")` or `str(4)`.
- `'int' object is not iterable`: you wrote `for x in 5`. You probably want `range(5)`.
- `'NoneType' ...`: see above.
- Not sure what something is? `print(type(x), x)`.

## Past the end, or a missing key

- `IndexError`: the last position is `len(nums) - 1`. Look for `i + 1` in a loop that goes up to the end, and for empty lists.
- `KeyError`: that key isn't in the dictionary. Use `.get(key, 0)` or check with `in`.

## Recursion that never stops

`RecursionError` means there's no smallest case, or you never reach it. Print the argument at the top of the function. It should get smaller every time.

## Too slow

Your code may be right, but it does too much work. Count the rounds for the biggest input:

- One loop over 100,000 items: 100,000 rounds. Fast.
- A loop in a loop: 10,000,000,000 rounds. Far too slow.
- `x in some_list`, `list.pop(0)` and `list.count` hide a loop. Inside a loop, that makes two.

People write this down as **Big O**: one loop is `O(n)`, a loop in a loop is `O(n²)`, and cutting the problem in half each round is `O(log n)`. A rough rule: up to 10,000,000 simple steps are fine.

```python
def is_fast_enough(rounds):
    return rounds <= 10_000_000

print(is_fast_enough(100_000))       # True
print(is_fast_enough(100_000 ** 2))  # False
```

The way out is usually to remember something, so you don't have to search for it again.

## Edge cases

Your idea works, but not for unusual input. Before you submit, try:

- an empty list or text, and one with a single item
- zero and negative numbers
- all items the same
- the answer sitting at the very start or the very end

## Wrong logic

It runs, but the answer is wrong. Don't change things at random. Take the smallest failing test, do it by hand, and print your variables each round. The first line where the program and your paper disagree is the bug.

## Read more

- [Automate the Boring Stuff: debugging](https://automatetheboringstuff.com/3e/chapter5.html)
- [Julia Evans: a debugging manifesto](https://jvns.ca/blog/2022/12/08/a-debugging-manifesto/)
