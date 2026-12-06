There are `numCourses` courses numbered `0` to `numCourses - 1`. Each pair `[a, b]` in `prerequisites` means you must take course `b` before course `a`.

Return `true` if it's possible to take every course, or `false` if the requirements make it impossible.

**Example 1**
```
Input: numCourses = 2, prerequisites = [[1,0]]
Output: true
```

**Example 2**
```
Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
Output: false
```

**Example 3**
```
Input: numCourses = 4, prerequisites = [[1,0],[2,1],[3,2],[1,3]]
Output: false
```

**Constraints**
- `1 <= numCourses <= 2000`
- `0 <= prerequisites.length <= 5000`
- All pairs are distinct.
