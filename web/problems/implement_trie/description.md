A **trie** (prefix tree) stores strings so you can look up whole words and prefixes quickly. Implement the `Trie` class:

- `Trie()` creates an empty trie.
- `insert(word)` adds `word`.
- `search(word)` returns `true` if `word` was inserted before, else `false`.
- `startsWith(prefix)` returns `true` if any inserted word starts with `prefix`, else `false`.

Each test is a list of operations and their arguments; the expected output lists every call's return value (`null` for the constructor and `insert`).

**Example 1**
```
Input:
["Trie","insert","search","search","startsWith","insert","search"]
[[],["plane"],["plane"],["plan"],["plan"],["plan"],["plan"]]
Output:
[null,null,true,false,true,null,true]
```

**Example 2**
```
Input:
["Trie","search","startsWith"]
[[],["a"],["a"]]
Output:
[null,false,false]
```

**Constraints**
- `1 <= word.length, prefix.length <= 2000`
- Words contain only lowercase English letters.
- At most `3 * 10^4` calls in total.
