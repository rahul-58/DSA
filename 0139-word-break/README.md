# 139. Word Break

- **Difficulty:** Medium
- **Topics:** Array, Hash Table, String, Dynamic Programming, Trie, Memoization, Brute-Force Search
- **Link:** https://leetcode.com/problems/word-break/

## Problem

Given a string `s` and a dictionary of strings `wordDict`, return `true` if `s` can be segmented into a space-separated sequence of one or more dictionary words.

**Note** that the same word in the dictionary may be reused multiple times in the segmentation.

**Example 1:**

```
Input: s = "leetcode", wordDict = ["leet","code"]
Output: true
Explanation: Return true because "leetcode" can be segmented as "leet code".
```

**Example 2:**

```
Input: s = "applepenapple", wordDict = ["apple","pen"]
Output: true
Explanation: Return true because "applepenapple" can be segmented as "apple pen apple".
Note that you are allowed to reuse a dictionary word.
```

**Example 3:**

```
Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
Output: false
```

**Constraints:**

- `1 <= s.length <= 300`
- `1 <= wordDict.length <= 1000`
- `1 <= wordDict[i].length <= 20`
- `s` and `wordDict[i]` consist of only lowercase English letters.
- All the strings of `wordDict` are **unique**.

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-23_122430_4ms.py](./2026-12-23_122430_4ms.py) | python3 | 4 ms (47.86%) | 19.3 MB (25.8%) | 2026-12-23 12:24 |
| [2026-12-23_124151_1ms.py](./2026-12-23_124151_1ms.py) | python3 | 1 ms (85.63%) | 19.4 MB (25.8%) | 2026-12-23 12:41 |
