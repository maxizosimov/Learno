You save `per_week` each week. Return how many weeks it takes to have at least `goal`. Use a loop.

**Example 1**
```
Input: goal = 10, per_week = 3
Output: 4
```

**Example 2**
```
Input: goal = 9, per_week = 3
Output: 3
```

<details open>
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
