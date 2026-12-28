# 354. Russian Doll Envelopes

- **Difficulty:** Hard
- **Topics:** Array, Binary Search, Dynamic Programming, Sorting, Longest Increasing Subsequence
- **Link:** https://leetcode.com/problems/russian-doll-envelopes/

## Problem

You are given a 2D array of integers `envelopes` where `envelopes[i] = [wi, hi]` represents the width and the height of an envelope.

One envelope can fit into another if and only if both the width and height of one envelope are greater than the other envelope's width and height.

Return *the maximum number of envelopes you can Russian doll (i.e., put one inside the other)*.

**Note:** You cannot rotate an envelope.

**Example 1:**

```
Input: envelopes = [[5,4],[6,4],[6,7],[2,3]]
Output: 3
Explanation: The maximum number of envelopes you can Russian doll is 3 ([2,3] => [5,4] => [6,7]).
```

**Example 2:**

```
Input: envelopes = [[1,1],[1,1],[1,1]]
Output: 1
```

**Constraints:**

- `1 <= envelopes.length <= 105`
- `envelopes[i].length == 2`
- `1 <= wi, hi <= 105`

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-28_151033_157ms.py](./2026-12-28_151033_157ms.py) | python3 | 157 ms (33%) | 54.9 MB (45.55%) | 2026-12-28 15:10 |
| [2026-12-28_151504_102ms.py](./2026-12-28_151504_102ms.py) | python3 | 102 ms (98.37%) | 54.8 MB (45.55%) | 2026-12-28 15:15 |
