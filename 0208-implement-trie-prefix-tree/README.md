# 208. Implement Trie (Prefix Tree)

- **Difficulty:** Medium
- **Topics:** Hash Table, String, Design, Trie
- **Link:** https://leetcode.com/problems/implement-trie-prefix-tree/

## Problem

A **trie** (pronounced as "try") or **prefix tree** is a tree data structure used to efficiently store and retrieve keys in a dataset of strings. There are various applications of this data structure, such as autocomplete and spellchecker.

Implement the Trie class:

- `Trie()` Initializes the trie object.
- `void insert(String word)` Inserts the string `word` into the trie.
- `boolean search(String word)` Returns `true` if the string `word` is in the trie (i.e., was inserted before), and `false` otherwise.
- `boolean startsWith(String prefix)` Returns `true` if there is a previously inserted string `word` that has the prefix `prefix`, and `false` otherwise.

**Example 1:**

```
Input
["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
Output
[null, null, true, false, true, null, true]

Explanation
Trie trie = new Trie();
trie.insert("apple");
trie.search("apple");   // return True
trie.search("app");     // return False
trie.startsWith("app"); // return True
trie.insert("app");
trie.search("app");     // return True
```

**Constraints:**

- `1 <= word.length, prefix.length <= 2000`
- `word` and `prefix` consist only of lowercase English letters.
- At most `3 * 104` calls **in total** will be made to `insert`, `search`, and `startsWith`.

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-29_120845_95ms.py](./2026-12-29_120845_95ms.py) | python3 | 95 ms (5.79%) | 36.9 MB (9.6%) | 2026-12-29 12:08 |
| [2026-12-29_121523_57ms.py](./2026-12-29_121523_57ms.py) | python3 | 57 ms (49.9%) | 34.2 MB (57.57%) | 2026-12-29 12:15 |
