A sorted array of **distinct** integers was rotated: some number of elements were moved from the front to the back, keeping their order. For example `[1,2,3,4,5]` rotated by 2 becomes `[3,4,5,1,2]`.

Given the rotated array `nums`, return its smallest element in O(log n) time.

**Example 1**
```
Input: nums = [5,6,1,2,3,4]
Output: 1
```

**Example 2**
```
Input: nums = [11,13,15,17]
Output: 11
```

**Example 3**
```
Input: nums = [2,1]
Output: 1
```

**Constraints**
- `1 <= nums.length <= 5000`
- All values are distinct.
