Given a string `s` and a list of words `wordDict`, return `true` if `s` can be split into a sequence of one or more dictionary words (with no letters left over). A word can be used any number of times.

**Example 1**
```
Input: s = "applepie", wordDict = ["apple","pie"]
Output: true
```

**Example 2**
```
Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
Output: false
```

**Example 3**
```
Input: s = "aaaa", wordDict = ["aa"]
Output: true
```

**Constraints**
- `1 <= s.length <= 300`
- `1 <= wordDict.length <= 1000`
- All words are distinct lowercase strings.
