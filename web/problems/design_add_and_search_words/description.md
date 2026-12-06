Build a `WordDictionary` that stores words and finds them with simple patterns:

- `WordDictionary()` creates an empty dictionary.
- `addWord(word)` stores `word`.
- `search(word)` returns `true` if a stored word matches `word`. In `word`, a dot `.` matches any single letter.

Each test is a list of operations and their arguments; the expected output lists every call's return value.

**Example 1**
```
Input:
["WordDictionary","addWord","addWord","addWord","search","search","search","search"]
[[],["bad"],["dad"],["mad"],["pad"],["bad"],[".ad"],["b.."]]
Output:
[null,null,null,null,false,true,true,true]
```

**Example 2**
```
Input:
["WordDictionary","search"]
[[],["."]]
Output:
[null,false]
```

**Constraints**
- `1 <= word.length <= 25`
- `word` in `addWord` has lowercase letters; in `search` it may also have dots.
- At most `10^4` calls in total.
