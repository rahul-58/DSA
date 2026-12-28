# 300. Longest Increasing Subsequence

- **Difficulty:** Medium
- **Topics:** Array, Binary Search, Dynamic Programming, Longest Increasing Subsequence
- **Link:** https://leetcode.com/problems/longest-increasing-subsequence/

## Problem

Given an integer array `nums`, return *the length of the longest **strictly increasing******subsequence***.

**Example 1:**

```
Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: The longest increasing subsequence is [2,3,7,101], therefore the length is 4.
```

**Example 2:**

```
Input: nums = [0,1,0,3,2,3]
Output: 4
```

**Example 3:**

```
Input: nums = [7,7,7,7,7,7,7]
Output: 1
```

**Constraints:**

- `1 <= nums.length <= 2500`
- `-104 <= nums[i] <= 104`

**Follow up:** Can you come up with an algorithm that runs in `O(n log(n))` time complexity?

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-28_143708_3ms.py](./2026-12-28_143708_3ms.py) | python3 | 3 ms (90.76%) | 19.5 MB (34.87%) | 2026-12-28 14:37 |
| [2026-12-28_144528_1247ms.py](./2026-12-28_144528_1247ms.py) | python3 | 1247 ms (49.7%) | 19.4 MB (57.09%) | 2026-12-28 14:45 |
