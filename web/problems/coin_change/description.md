You're given coin values `coins` (with an unlimited supply of each) and a total `amount`.

Return the **fewest coins** that add up exactly to `amount`, or `-1` if it can't be done.

**Example 1**
```
Input: coins = [1,2,5], amount = 11
Output: 3
```

**Example 2**
```
Input: coins = [2], amount = 3
Output: -1
```

**Example 3**
```
Input: coins = [1], amount = 0
Output: 0
```

**Constraints**
- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 2^31 - 1`
- `0 <= amount <= 10^4`
