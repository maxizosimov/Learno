Return the sum of the digits of `n`. `n % 10` is the last digit, and `n // 10` removes it.

**Example 1**
```
Input: n = 347
Output: 14
```

**Example 2**
```
Input: n = 20
Output: 2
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
