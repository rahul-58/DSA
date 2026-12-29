# 102. Binary Tree Level Order Traversal

- **Difficulty:** Medium
- **Topics:** Tree, Breadth-First Search, Binary Tree
- **Link:** https://leetcode.com/problems/binary-tree-level-order-traversal/

## Problem

Given the `root` of a binary tree, return *the level order traversal of its nodes' values*. (i.e., from left to right, level by level).

**Example 1:**

![image](https://assets.leetcode.com/uploads/2021/02/19/tree1.jpg)

```
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

**Example 2:**

```
Input: root = [1]
Output: [[1]]
```

**Example 3:**

```
Input: root = []
Output: []
```

**Constraints:**

- The number of nodes in the tree is in the range `[0, 2000]`.
- `-1000 <= Node.val <= 1000`

## Hints

<details><summary>Hint 1</summary>Use a queue to perform BFS.</details>

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-28_214804_0ms.py](./2026-12-28_214804_0ms.py) | python3 | 0 ms (100%) | 19.7 MB (79.98%) | 2026-12-28 21:48 |
| [2026-12-28_215455_0ms.py](./2026-12-28_215455_0ms.py) | python3 | 0 ms (100%) | 19.9 MB (54.56%) | 2026-12-28 21:54 |
