`nums` is a sorted array of **distinct** integers that may have been rotated (some elements moved from the front to the back, in order), like `[4,5,6,7,0,1,2]`.

Return the index of `target` in `nums`, or `-1` if it isn't there. Your solution must run in O(log n) time.

**Example 1**
```
Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
```

**Example 2**
```
Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1
```

**Example 3**
```
Input: nums = [1], target = 0
Output: -1
```

**Constraints**
- `1 <= nums.length <= 5000`
- All values are distinct.
