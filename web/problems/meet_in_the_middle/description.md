Two people start at positions `left` and `right` on a line, with `left <= right`. Each round, the left one moves up 1 and then, if they haven't met or passed, the right one moves down 2. Return the position of the left one when `left >= right`.

**Example 1**
```
Input: left = 0, right = 6
Output: 2
```

**Example 2**
```
Input: left = 3, right = 3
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
