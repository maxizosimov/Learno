Given an integer array `nums`, return every **distinct** triplet of values `[a, b, c]` taken from three different positions of the array, such that `a + b + c == 0`.

No triplet may appear twice. Triplets and the numbers inside them can be in any order.

You may return the answer in any order.

**Example 1**
```
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
```

**Example 2**
```
Input: nums = [0,1,1]
Output: []
```

**Example 3**
```
Input: nums = [0,0,0]
Output: [[0,0,0]]
```

**Constraints**
- `3 <= nums.length <= 3000`
- `-10^5 <= nums[i] <= 10^5`
