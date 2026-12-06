Given an integer array `nums`, return an array `answer` where `answer[i]` is the product of every element of `nums` **except** `nums[i]`.

Solve it in O(n) time **without using division**.

**Example 1**
```
Input: nums = [2,3,4,5]
Output: [60,40,30,24]
```

**Example 2**
```
Input: nums = [-1,2,0,3]
Output: [0,0,-6,0]
```

**Example 3**
```
Input: nums = [7,1]
Output: [1,7]
```

**Constraints**
- `2 <= nums.length <= 10^5`
- `-30 <= nums[i] <= 30`
- Every product fits in a 32-bit integer.

**Follow-up:** can you do it using O(1) extra space, not counting the output array?
