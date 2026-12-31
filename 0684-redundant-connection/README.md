# 684. Redundant Connection

- **Difficulty:** Medium
- **Topics:** Depth-First Search, Breadth-First Search, Union-Find, Graph Theory
- **Link:** https://leetcode.com/problems/redundant-connection/

## Problem

In this problem, a tree is an **undirected graph** that is connected and has no cycles.

You are given a graph that started as a tree with `n` nodes labeled from `1` to `n`, with one additional edge added. The added edge has two **different** vertices chosen from `1` to `n`, and was not an edge that already existed. The graph is represented as an array `edges` of length `n` where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the graph.

Return *an edge that can be removed so that the resulting graph is a tree of*`n`*nodes*. If there are multiple answers, return the answer that occurs last in the input.

**Example 1:**

![image](https://assets.leetcode.com/uploads/2021/05/02/reduntant1-1-graph.jpg)

```
Input: edges = [[1,2],[1,3],[2,3]]
Output: [2,3]
```

**Example 2:**

![image](https://assets.leetcode.com/uploads/2021/05/02/reduntant1-2-graph.jpg)

```
Input: edges = [[1,2],[2,3],[3,4],[1,4],[1,5]]
Output: [1,4]
```

**Constraints:**

- `n == edges.length`
- `3 <= n <= 1000`
- `edges[i].length == 2`
- `1 <= ai < bi <= edges.length`
- `ai != bi`
- There are no repeated edges.
- The given graph is connected.

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-30_173515_78ms.py](./2026-12-30_173515_78ms.py) | python3 | 78 ms (7.44%) | 20.1 MB (9.95%) | 2026-12-30 17:35 |
| [2026-12-30_174210_58ms.py](./2026-12-30_174210_58ms.py) | python3 | 58 ms (9.48%) | 20 MB (9.95%) | 2026-12-30 17:42 |
| [2026-12-30_174756_1ms.py](./2026-12-30_174756_1ms.py) | python3 | 1 ms (85.35%) | 19.7 MB (14.74%) | 2026-12-30 17:47 |
| [2026-12-30_175126_1ms.py](./2026-12-30_175126_1ms.py) | python3 | 1 ms (85.35%) | 19.9 MB (12.21%) | 2026-12-30 17:51 |
