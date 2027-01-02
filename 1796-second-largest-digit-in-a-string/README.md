# 1796. Second Largest Digit in a String

- **Difficulty:** Easy
- **Topics:** Hash Table, String
- **Link:** https://leetcode.com/problems/second-largest-digit-in-a-string/

## Problem

Given an alphanumeric string `s`, return *the **second largest** numerical digit that appears in*`s`*, or*`-1`*if it does not exist*.

An **alphanumeric******string is a string consisting of lowercase English letters and digits.

**Example 1:**

```
Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
```

**Example 2:**

```
Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit.
```

**Constraints:**

- `1 <= s.length <= 500`
- `s` consists of only lowercase English letters and digits.

## Hints

<details><summary>Hint 1</summary>First of all, get the distinct characters since we are only interested in those</details>
<details><summary>Hint 2</summary>Let's note that there might not be any digits.</details>

## Solutions

| File | Language | Runtime | Memory | Submitted |
|------|----------|---------|--------|-----------|
| [2027-01-01_163653_3ms.py](./2027-01-01_163653_3ms.py) | python3 | 3 ms (61.28%) | 19.5 MB (17.16%) | 2027-01-01 16:36 |
