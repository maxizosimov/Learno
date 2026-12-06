Given a list of strings `strs`, put the anagrams together: return a list of groups, where every group holds all the strings that are made of exactly the same letters.

Both the groups and the strings inside each group can be in any order.

You may return the answer in any order.

**Example 1**
```
Input: strs = ["stop","pots","cat","tops","act","dog"]
Output: [["stop","pots","tops"],["cat","act"],["dog"]]
```

**Example 2**
```
Input: strs = [""]
Output: [[""]]
```

**Example 3**
```
Input: strs = ["z"]
Output: [["z"]]
```

**Constraints**
- `1 <= strs.length <= 10^4`
- `0 <= strs[i].length <= 100`
- Strings contain only lowercase English letters.
