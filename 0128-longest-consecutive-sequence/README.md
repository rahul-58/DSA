# 128. Longest Consecutive Sequence

- **Difficulty:** Medium
- **Topics:** Array, Hash Table, Union-Find
- **Link:** https://leetcode.com/problems/longest-consecutive-sequence/

## Problem

Given an unsorted array of integers `nums`, return *the length of the longest consecutive elements sequence.*

You must write an algorithm that runs in `O(n)` time.

**Example 1:**

```
Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
```

**Example 2:**

```
Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
```

**Example 3:**

```
Input: nums = [1,0,1,2]
Output: 3
```

**Constraints:**

- `0 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2026-12-27_191636_67ms.py](./2026-12-27_191636_67ms.py) | python3 | 67 ms (16.1%) | 32.6 MB (96.54%) | 2026-12-27 19:16 |
| [2026-12-27_192208_48ms.py](./2026-12-27_192208_48ms.py) | python3 | 48 ms (75.85%) | 36.6 MB (28.52%) | 2026-12-27 19:22 |
| [2026-12-27_192943_259ms.py](./2026-12-27_192943_259ms.py) | python3 | 259 ms (5.05%) | 66.9 MB (5.03%) | 2026-12-27 19:29 |
