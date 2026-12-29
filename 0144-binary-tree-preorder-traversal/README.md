# 144. Binary Tree Preorder Traversal

- **Difficulty:** Easy
- **Topics:** Stack, Tree, Depth-First Search, Binary Tree
- **Link:** https://leetcode.com/problems/binary-tree-preorder-traversal/

## Problem

Given the `root` of a binary tree, return *the preorder traversal of its nodes' values*.

**Example 1:**

**Input:** root = [1,null,2,3]

**Output:** [1,2,3]

**Explanation:**

![image](https://assets.leetcode.com/uploads/2024/08/29/screenshot-2024-08-29-202743.png)

**Example 2:**

**Input:** root = [1,2,3,4,5,null,8,null,null,6,7,9]

**Output:** [1,2,4,5,6,7,3,8,9]

**Explanation:**

![image](https://assets.leetcode.com/uploads/2024/08/29/tree_2.png)

**Example 3:**

**Input:** root = []

**Output:** []

**Example 4:**

**Input:** root = [1]

**Output:** [1]

**Constraints:**

- The number of nodes in the tree is in the range `[0, 100]`.
- `-100 <= Node.val <= 100`

**Follow up:** Recursive solution is trivial, could you do it iteratively?

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-29_112835_0ms.py](./2026-12-29_112835_0ms.py) | python3 | 0 ms (100%) | 19.2 MB (28.64%) | 2026-12-29 11:28 |
| [2026-12-29_113225_0ms.py](./2026-12-29_113225_0ms.py) | python3 | 0 ms (100%) | 19.2 MB (28.64%) | 2026-12-29 11:32 |
