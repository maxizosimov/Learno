You're given an array `height`. Picture a vertical wall of height `height[i]` standing at position `i` on the x-axis.

Choose two walls. Together with the x-axis they form a container, which holds `(j - i) * min(height[i], height[j])` units of water. Return the most water any pair of walls can hold.

**Example 1**
```
Input: height = [2,8,6,2,5,4,8,3,7]
Output: 49
```

**Example 2**
```
Input: height = [1,1]
Output: 1
```

**Example 3**
```
Input: height = [4,3,2,1,4]
Output: 16
```

**Constraints**
- `2 <= height.length <= 10^5`
- `0 <= height[i] <= 10^4`
