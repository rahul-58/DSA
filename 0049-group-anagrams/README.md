# 49. Group Anagrams

- **Difficulty:** Medium
- **Topics:** Array, Hash Table, String, Sorting
- **Link:** https://leetcode.com/problems/group-anagrams/

## Problem

Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

**Example 1:**

**Input:** strs = ["eat","tea","tan","ate","nat","bat"]

**Output:** [["bat"],["nat","tan"],["ate","eat","tea"]]

**Explanation:**

- There is no string in strs that can be rearranged to form `"bat"`.
- The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.
- The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.

**Example 2:**

**Input:** strs = [""]

**Output:** [[""]]

**Example 3:**

**Input:** strs = ["a"]

**Output:** [["a"]]

**Constraints:**

- `1 <= strs.length <= 104`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-28_162606_10ms.py](./2026-12-28_162606_10ms.py) | python3 | 10 ms (97%) | 22 MB (55.61%) | 2026-12-28 16:26 |
| [2026-12-28_163156_18ms.py](./2026-12-28_163156_18ms.py) | python3 | 18 ms (26.74%) | 24 MB (13.19%) | 2026-12-28 16:31 |
