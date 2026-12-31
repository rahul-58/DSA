# 212. Word Search II

- **Difficulty:** Hard
- **Topics:** Array, String, Backtracking, Trie, Matrix
- **Link:** https://leetcode.com/problems/word-search-ii/

## Problem

Given an `m x n` `board` of characters and a list of strings `words`, return *all words on the board*.

Each word must be constructed from letters of sequentially adjacent cells, where **adjacent cells** are horizontally or vertically neighboring. The same letter cell may not be used more than once in a word.

**Example 1:**

![image](https://assets.leetcode.com/uploads/2020/11/07/search1.jpg)

```
Input: board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]
Output: ["eat","oath"]
```

**Example 2:**

![image](https://assets.leetcode.com/uploads/2020/11/07/search2.jpg)

```
Input: board = [["a","b"],["c","d"]], words = ["abcb"]
Output: []
```

**Constraints:**

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 12`
- `board[i][j]` is a lowercase English letter.
- `1 <= words.length <= 3 * 104`
- `1 <= words[i].length <= 10`
- `words[i]` consists of lowercase English letters.
- All the strings of `words` are unique.

## Hints

<details><summary>Hint 1</summary>You would need to optimize your backtracking to pass the larger test. Could you stop backtracking earlier?</details>
<details><summary>Hint 2</summary>If the current candidate does not exist in all words&#39; prefix, you could stop backtracking immediately. What kind of data structure could answer such query efficiently? Does a hash table work? Why or why not? How about a Trie? If you would like to learn how to implement a basic trie, please work on this problem: <a href="https://leetcode.com/problems/implement-trie-prefix-tree/">Implement Trie (Prefix Tree)</a> first.</details>

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-30_181918_6635ms.py](./2026-12-30_181918_6635ms.py) | python3 | 6635 ms (15.92%) | 22.1 MB (5.77%) | 2026-12-30 18:19 |
| [2026-12-30_182458_5009ms.py](./2026-12-30_182458_5009ms.py) | python3 | 5009 ms (42.52%) | 21.9 MB (5.77%) | 2026-12-30 18:24 |
