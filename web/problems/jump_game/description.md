You start at index `0` of the array `nums`. From index `i` you can jump forward **up to** `nums[i]` positions.

Return `true` if you can reach the last index, otherwise `false`.

**Example 1**
```
Input: nums = [2,3,1,1,4]
Output: true
```

**Example 2**
```
Input: nums = [3,2,1,0,4]
Output: false
```

**Example 3**
```
Input: nums = [0]
Output: true
```

**Constraints**
- `1 <= nums.length <= 10^4`
- `0 <= nums[i] <= 10^5`
