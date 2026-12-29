# 1161. Maximum Level Sum of a Binary Tree

- **Difficulty:** Medium
- **Topics:** Tree, Depth-First Search, Breadth-First Search, Binary Tree
- **Link:** https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/

## Problem

Given the `root` of a binary tree, the level of its root is `1`, the level of its children is `2`, and so on.

Return the **smallest** level `x` such that the sum of all the values of nodes at level `x` is **maximal**.

**Example 1:**

![image](https://assets.leetcode.com/uploads/2019/05/03/capture.JPG)

```
Input: root = [1,7,0,7,-8,null,null]
Output: 2
Explanation: 
Level 1 sum = 1.
Level 2 sum = 7 + 0 = 7.
Level 3 sum = 7 + -8 = -1.
So we return the level with the maximum sum which is level 2.
```

**Example 2:**

```
Input: root = [989,null,10250,98693,-89388,null,null,null,-32127]
Output: 2
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 104]`.
- `-105 <= Node.val <= 105`

## Hints

<details><summary>Hint 1</summary>Calculate the sum for each level then find the level with the maximum sum.</details>
<details><summary>Hint 2</summary>How can you traverse the tree ?</details>
<details><summary>Hint 3</summary>How can you sum up the values for every level ?</details>
<details><summary>Hint 4</summary>Use DFS or BFS to traverse the tree keeping the level of each node, and sum up those values with a map or a frequency array.</details>

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-29_115619_19ms.py](./2026-12-29_115619_19ms.py) | python3 | 19 ms (88.44%) | 22.6 MB (97.99%) | 2026-12-29 11:56 |
| [2026-12-29_120054_38ms.py](./2026-12-29_120054_38ms.py) | python3 | 38 ms (13.57%) | 23.1 MB (28.37%) | 2026-12-29 12:00 |
