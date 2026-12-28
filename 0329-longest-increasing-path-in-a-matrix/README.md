# 329. Longest Increasing Path in a Matrix

- **Difficulty:** Hard
- **Topics:** Array, Dynamic Programming, Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort, Memoization, Matrix, Directed Acyclic Graph
- **Link:** https://leetcode.com/problems/longest-increasing-path-in-a-matrix/

## Problem

Given an `m x n` integers `matrix`, return *the length of the longest increasing path in*`matrix`.

From each cell, you can either move in four directions: left, right, up, or down. You **may not** move **diagonally** or move **outside the boundary** (i.e., wrap-around is not allowed).

**Example 1:**

![image](https://assets.leetcode.com/uploads/2021/01/05/grid1.jpg)

```
Input: matrix = [[9,9,4],[6,6,8],[2,1,1]]
Output: 4
Explanation: The longest increasing path is [1, 2, 6, 9].
```

**Example 2:**

![image](https://assets.leetcode.com/uploads/2021/01/27/tmp-grid.jpg)

```
Input: matrix = [[3,4,5],[3,2,6],[2,2,1]]
Output: 4
Explanation: The longest increasing path is [3, 4, 5, 6]. Moving diagonally is not allowed.
```

**Example 3:**

```
Input: matrix = [[1]]
Output: 1
```

**Constraints:**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 200`
- `0 <= matrix[i][j] <= 231 - 1`

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-28_115046_171ms.py](./2026-12-28_115046_171ms.py) | python3 | 171 ms (18.77%) | 36.3 MB (29.27%) | 2026-12-28 11:50 |
| [2026-12-28_120023_141ms.py](./2026-12-28_120023_141ms.py) | python3 | 141 ms (47.05%) | 20.2 MB (91.61%) | 2026-12-28 12:00 |
