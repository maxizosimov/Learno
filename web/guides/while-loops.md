# While Loops

A `for` loop goes through things you already have. A `while` loop keeps going **until something happens**.

## The core idea

```python
water = 10
glasses = 0
while water >= 3:
    water = water - 3
    glasses = glasses + 1
print(glasses)  # 3
print(water)    # 1
```

Python checks the test, runs the indented lines, then checks again. When the test is false, it goes on below the loop. If the test is false right away, the lines never run.

## The three questions

Before writing a `while`, answer these:

1. **When am I done?** Write that down, then turn it around: the test says when to *continue*.
2. **What changes every round?** Something in the test must change, or the loop runs forever.
3. **What is true afterwards?** Here: less than 3 water is left.

## Taking a number apart

`n % 10` is the last digit and `n // 10` is everything before it. Together they walk through a number from right to left:

```python
n = 507
while n > 0:
    print(n % 10)   # 7, then 0, then 5
    n = n // 10
```

## Walking through a list yourself

Sometimes you want to decide when to move on. Then you keep the position in a variable:

```python
line = ["_", "_", "x", "_"]
i = 0
while i < len(line) and line[i] == "_":
    i = i + 1
print(i)  # 2
```

The order of the test matters. `i < len(line)` comes first, so Python never looks past the end.

## Common mistakes

- An endless loop: you forgot to change the variable, or you change the wrong one. Learno stops it after 10 seconds.
- Being off by one: try your loop by hand with the smallest input.
- Using `while` to go through a list from start to end. `for` is shorter and can't run forever.

## Read more

- [Automate the Boring Stuff: loops](https://automatetheboringstuff.com/3e/chapter3.html)
- [Python Tutor](https://pythontutor.com/): see why your loop doesn't stop
