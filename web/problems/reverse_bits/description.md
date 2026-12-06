Treat `n` as a **32-bit unsigned integer**: write it as exactly 32 binary digits, padding with leading zeros. Reverse the order of those 32 bits and return the resulting number.

For example, `n = 1` is `000…0001`, which reversed is `1000…000`, or `2147483648`.

**Example 1**
```
Input: n = 43261596
Output: 964176192
```

**Example 2**
```
Input: n = 1
Output: 2147483648
```

**Example 3**
```
Input: n = 4294967293
Output: 3221225471
```

**Constraints**
- `0 <= n <= 2^32 - 1`
