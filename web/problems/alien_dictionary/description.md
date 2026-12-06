An alien language uses lowercase English letters, but in an unknown order. You're given a list `words` that is **sorted** by the rules of that language.

Return a string of all the letters that appear in `words`, ordered in a way consistent with the sorting. If several orders fit, return any of them. If no order fits (the list contradicts itself), return `""`.

Words are compared like in a dictionary: at the first position where they differ, the word with the earlier letter comes first. If one word is a prefix of the other, the shorter word comes first.

Any valid answer is accepted.

**Example 1**
```
Input: words = ["wrt","wrf","er","ett","rftt"]
Output: "wertf"
```

**Example 2**
```
Input: words = ["z","x"]
Output: "zx"
```

**Example 3**
```
Input: words = ["z","x","z"]
Output: ""
```

**Constraints**
- `1 <= words.length <= 100`
- `1 <= words[i].length <= 100`
- Words contain lowercase English letters.
