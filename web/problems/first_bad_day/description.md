Return the sum of the numbers before the first `0`. If there is no `0`, add up everything. Take care not to run past the end of the list.

**Example 1**
```
Input: nums = [3,4,0,9]
Output: 7
```

**Example 2**
```
Input: nums = [1,2]
Output: 3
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
