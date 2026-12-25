# 962. Maximum Width Ramp

- **Difficulty:** Medium
- **Topics:** Array, Two Pointers, Stack, Monotonic Stack
- **Link:** https://leetcode.com/problems/maximum-width-ramp/

## Problem

A **ramp** in an integer array `nums` is a pair `(i, j)` for which `i < j` and `nums[i] <= nums[j]`. The **width** of such a ramp is `j - i`.

Given an integer array `nums`, return *the maximum width of a **ramp** in*`nums`. If there is no **ramp** in `nums`, return `0`.

**Example 1:**

```
Input: nums = [6,0,8,2,1,5]
Output: 4
Explanation: The maximum width ramp is achieved at (i, j) = (1, 5): nums[1] = 0 and nums[5] = 5.
```

**Example 2:**

```
Input: nums = [9,8,1,0,1,9,4,0,4,1]
Output: 7
Explanation: The maximum width ramp is achieved at (i, j) = (2, 9): nums[2] = 1 and nums[9] = 1.
```

**Constraints:**

- `2 <= nums.length <= 5 * 104`
- `0 <= nums[i] <= 5 * 104`

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-24_122745_40ms.py](./2026-12-24_122745_40ms.py) | python3 | 40 ms (93.32%) | 28.1 MB (23.19%) | 2026-12-24 12:27 |
| [2026-12-24_141801_86ms.py](./2026-12-24_141801_86ms.py) | python3 | 86 ms (12.24%) | 26.7 MB (75.51%) | 2026-12-24 14:18 |
| [2026-12-24_192544_57ms.py](./2026-12-24_192544_57ms.py) | python3 | 57 ms (24.3%) | 26.5 MB (91.09%) | 2026-12-24 19:25 |
