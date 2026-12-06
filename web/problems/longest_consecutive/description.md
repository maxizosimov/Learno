Given an unsorted integer array `nums`, return the length of the longest run of consecutive integers (like `5, 6, 7, 8`) whose values all appear in `nums`. Order in the array doesn't matter, and duplicates count once.

Aim for O(n) time.

**Example 1**
```
Input: nums = [50,4,200,1,3,2]
Output: 4
```

**Example 2**
```
Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
```

**Example 3**
```
Input: nums = []
Output: 0
```

**Constraints**
- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
