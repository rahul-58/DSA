# 198. House Robber

- **Difficulty:** Medium
- **Topics:** Array, Dynamic Programming
- **Link:** https://leetcode.com/problems/house-robber/

## Problem

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and **it will automatically contact the police if two adjacent houses were broken into on the same night**.

Given an integer array `nums` representing the amount of money of each house, return *the maximum amount of money you can rob tonight **without alerting the police***.

**Example 1:**

```
Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.
```

**Example 2:**

```
Input: nums = [2,7,9,3,1]
Output: 12
Explanation: Rob house 1 (money = 2), rob house 3 (money = 9) and rob house 5 (money = 1).
Total amount you can rob = 2 + 9 + 1 = 12.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 400`

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-30_185722_0ms.py](./2026-12-30_185722_0ms.py) | python3 | 0 ms (100%) | 19.2 MB (27.24%) | 2026-12-30 18:57 |
| [2026-12-30_190239_0ms.py](./2026-12-30_190239_0ms.py) | python3 | 0 ms (100%) | 19.1 MB (60.37%) | 2026-12-30 19:02 |
