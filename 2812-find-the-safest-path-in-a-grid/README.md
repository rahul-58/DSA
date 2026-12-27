# 2812. Find the Safest Path in a Grid

- **Difficulty:** Medium
- **Topics:** Array, Binary Search, Breadth-First Search, Union-Find, Heap (Priority Queue), Matrix
- **Link:** https://leetcode.com/problems/find-the-safest-path-in-a-grid/

## Problem

You are given a **0-indexed** 2D matrix `grid` of size `n x n`, where `(r, c)` represents:

- A cell containing a thief if `grid[r][c] = 1`
- An empty cell if `grid[r][c] = 0`

You are initially positioned at cell `(0, 0)`. In one move, you can move to any adjacent cell in the grid, including cells containing thieves.

The **safeness factor** of a path on the grid is defined as the **minimum** manhattan distance from any cell in the path to any thief in the grid.

Return *the **maximum safeness factor** of all paths leading to cell*`(n - 1, n - 1)`*.*

An **adjacent** cell of cell `(r, c)`, is one of the cells `(r, c + 1)`, `(r, c - 1)`, `(r + 1, c)` and `(r - 1, c)` if it exists.

The **Manhattan distance** between two cells `(a, b)` and `(x, y)` is equal to `|a - x| + |b - y|`, where `|val|` denotes the absolute value of val.

**Example 1:**

![image](https://assets.leetcode.com/uploads/2023/07/02/example1.png)

```
Input: grid = [[1,0,0],[0,0,0],[0,0,1]]
Output: 0
Explanation: All paths from (0, 0) to (n - 1, n - 1) go through the thieves in cells (0, 0) and (n - 1, n - 1).
```

**Example 2:**

![image](https://assets.leetcode.com/uploads/2023/07/02/example2.png)

```
Input: grid = [[0,0,1],[0,0,0],[0,0,0]]
Output: 2
Explanation: The path depicted in the picture above has a safeness factor of 2 since:
- The closest cell of the path to the thief at cell (0, 2) is cell (0, 0). The distance between them is | 0 - 0 | + | 0 - 2 | = 2.
It can be shown that there are no other paths with a higher safeness factor.
```

**Example 3:**

![image](https://assets.leetcode.com/uploads/2023/07/02/example3.png)

```
Input: grid = [[0,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,0]]
Output: 2
Explanation: The path depicted in the picture above has a safeness factor of 2 since:
- The closest cell of the path to the thief at cell (0, 3) is cell (1, 2). The distance between them is | 0 - 1 | + | 3 - 2 | = 2.
- The closest cell of the path to the thief at cell (3, 0) is cell (3, 2). The distance between them is | 3 - 3 | + | 0 - 2 | = 2.
It can be shown that there are no other paths with a higher safeness factor.
```

**Constraints:**

- `1 <= grid.length == n <= 400`
- `grid[i].length == n`
- `grid[i][j]` is either `0` or `1`.
- There is at least one thief in the `grid`.

## Hints

<details><summary>Hint 1</summary>Consider using both BFS and binary search together.</details>
<details><summary>Hint 2</summary>Launch a BFS starting from all the cells containing thieves to calculate d[x][y] which is the smallest Manhattan distance from (x, y) to the nearest grid that contains thieves.</details>
<details><summary>Hint 3</summary>To check if the bottom-right cell of the grid can be reached through a path of safeness factor v, eliminate all cells (x, y) such that grid[x][y]  < v. if (0, 0) and (n - 1, n - 1) are still connected, there exists a path between (0, 0) and (n - 1, n - 1) of safeness factor v.</details>
<details><summary>Hint 4</summary>Binary search over the final safeness factor v.</details>

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-26_172158_5977ms.py](./2026-12-26_172158_5977ms.py) | python3 | 5977 ms (6.97%) | 33.7 MB (60.48%) | 2026-12-26 17:21 |
| [2026-12-26_172426_3721ms.py](./2026-12-26_172426_3721ms.py) | python3 | 3721 ms (36.46%) | 89 MB (5.09%) | 2026-12-26 17:24 |
| [2026-12-26_173623_3140ms.py](./2026-12-26_173623_3140ms.py) | python3 | 3140 ms (58.18%) | 29.5 MB (83.13%) | 2026-12-26 17:36 |
| [2026-12-26_214844_3270ms.py](./2026-12-26_214844_3270ms.py) | python3 | 3270 ms (53.64%) | 80.8 MB (5.09%) | 2026-12-26 21:48 |
