# 542. 01 Matrix

- **Difficulty:** Medium
- **Topics:** Array, Dynamic Programming, Breadth-First Search, Matrix
- **Link:** https://leetcode.com/problems/01-matrix/

## Problem

Given an `m x n` binary matrix `mat`, return *the distance of the nearest*`0`*for each cell*.

The distance between two cells sharing a common edge is `1`.

**Example 1:**

![image](https://assets.leetcode.com/uploads/2021/04/24/01-1-grid.jpg)

```
Input: mat = [[0,0,0],[0,1,0],[0,0,0]]
Output: [[0,0,0],[0,1,0],[0,0,0]]
```

**Example 2:**

![image](https://assets.leetcode.com/uploads/2021/04/24/01-2-grid.jpg)

```
Input: mat = [[0,0,0],[0,1,0],[1,1,1]]
Output: [[0,0,0],[0,1,0],[1,2,1]]
```

**Constraints:**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n <= 104`
- `1 <= m * n <= 104`
- `mat[i][j]` is either `0` or `1`.
- There is at least one `0` in `mat`.

**Note:** This question is the same as 1765: https://leetcode.com/problems/map-of-highest-peak/

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-24_174212_168ms.py](./2026-12-24_174212_168ms.py) | python3 | 168 ms (18.11%) | 22.3 MB (50.73%) | 2026-12-24 17:42 |
