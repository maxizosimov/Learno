# Math & Geometry

You rarely need hard math here. You need to take numbers apart, think in grids, and spot a shortcut.

## Digits

`% 10` reads the last digit, `// 10` drops it. Going the other way, `* 10 + digit` adds one at the end:

```python
number = 0
for digit in [4, 0, 7]:
    number = number * 10 + digit
print(number)  # 407
```

```text
0 * 10 + 4 = 4
4 * 10 + 0 = 40
40 * 10 + 7 = 407
```

## Remainders go in circles

Anything that repeats is a remainder: days of the week, seats at a round table, hours on a clock.

```python
days = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
print(days[(5 + 10) % 7])  # tue
```

## You often only need to check up to the square root

Divisors come in pairs. For 36: 1 and 36, 2 and 18, 3 and 12, 4 and 9, 6 and 6. After 6, the same pairs come back the other way round. So looking up to the square root finds them all. For 1,000,000 that's 1,000 steps instead of 1,000,000.

## Grids

Draw a small grid with row and column numbers and follow *one* cell. Where does it go? Write that as a formula, then try it on a second cell.

```text
(0,0) (0,1) (0,2)
(1,0) (1,1) (1,2)
(2,0) (2,1) (2,2)
```

On one diagonal, `row - col` is always the same. On the other one, `row + col` is:

```python
print([(r, c) for r in range(3) for c in range(3) if r + c == 2])  # [(0, 2), (1, 1), (2, 0)]
```

## How to recognise it

- The input is one number, or a grid that has to be turned or walked in a certain order
- "Without converting to a string", "in place"
- A brute-force count would take billions of steps

## Common mistakes

- Negative numbers. In Python, `-7 // 2` is `-4` and `-7 % 10` is `3`.
- Comparing decimal numbers with `==`. `0.1 + 0.2` isn't exactly `0.3`.
- Changing a grid while you still need the old values.
- Forgetting 0 and 1.

## Read more

- [Python tutorial: numbers](https://docs.python.org/3/tutorial/introduction.html)
