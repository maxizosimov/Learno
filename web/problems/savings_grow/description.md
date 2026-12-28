A field starts with `start` rabbits, and every month their number doubles. Return after how many months there are **more than** `limit`.

**Example 1**
```
Input: start = 2, limit = 10
Output: 3
```

**Example 2**
```
Input: start = 5, limit = 5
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
