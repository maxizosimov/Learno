Return the biggest number that divides evenly into both `a` and `b`. While `b` isn't `0`, replace the pair `a, b` by `b, a % b`. Then `a` is the answer.

**Example 1**
```
Input: a = 12, b = 18
Output: 6
```

**Example 2**
```
Input: a = 7, b = 5
Output: 1
```

<details>
<summary>Reminder: while loops</summary>

A `while` loop keeps going as long as its test is true. Use it when you don't know how many rounds you need.

```python
candles = 3
while candles > 0:
    print(candles)    # 3, 2, 1
    candles -= 1
```

- Something inside the loop must change the test, or it never stops. If you see "Time Limit Exceeded", check that first.
- `x += 1` means `x = x + 1`. `x //= 2` means `x = x // 2`.
- `break` leaves the loop straight away.

</details>
