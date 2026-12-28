# Tries

A trie (say "try") stores words so that words with the same beginning share it. It's what's behind autocomplete.

## The core idea

The words *car*, *cat* and *do*:

```text
        (start)
        /     \
       c       d
       |       |
       a       o *
      / \
   r *   t *          * = a word ends here
```

Each step down is one letter. To see if anything starts with *ca*, take two steps. It doesn't matter whether there are ten words or ten million.

## In code

Every node needs two things: its children, and whether a word ends there. Here it counts, for a list of file paths, how many files are below a folder:

```python
class Folder:
    def __init__(self):
        self.children = {}
        self.files = 0

root = Folder()
for path in ["src/app/main", "src/app/test", "src/lib", "docs"]:
    node = root
    for part in path.split("/"):
        if part not in node.children:
            node.children[part] = Folder()
        node = node.children[part]
        node.files += 1

print(root.children["src"].files)                  # 3
print(root.children["src"].children["app"].files)  # 2
```

It's the same thing with folder names instead of letters. The pattern is always: **start at the root, walk one step per piece, create what's missing.** When you search, you stop instead of creating.

## Why the marker for the end?

If you store *card*, the path *c-a-r* exists too. But was *car* itself added? Only the marker tells you.

## When is it better than a set?

- "Is this exact word there?" A set is simpler and just as fast.
- "Does any word *start* with this?", "suggest endings", "one letter can be anything": a trie.
- Searching for many words at once, for example in a grid of letters: you can stop as soon as no word goes on this way.

## What it costs

Adding and searching take as many steps as the word has letters. Memory: at most one node per letter of all the words.

## Common mistakes

- Forgetting the marker, or treating every existing path as a word.
- Moving `root` itself while walking. Use a second variable.
- With a wildcard, you have to try *all* children, so you need recursion.

## Read more

- [Wikipedia: trie](https://en.wikipedia.org/wiki/Trie)
