# 3. Longest Substring Without Repeating Characters  [Medium]
# Topics: Hash Table, String, Sliding Window
# Runtime: 295 ms (beats 20.5%) | Memory: 19.8 MB (beats 84.05%)
# Solved in 1 min
# Submitted: 2026-12-22 22:46
# https://leetcode.com/problems/longest-substring-without-repeating-characters/

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        # Approach: Sliding window and two pointers
        # Use a dictionary to store the frequency of each character in the
        # current window. We iterate right over the string and expand the window.
        # If the current character is already present in the window, we have
        # a duplicate character. In that case, keep moving left forward and
        # decrease the frequency of characters from the dictionary until the
        # duplicate character is removed.
        # Once the window contains unique characters, add the current character,
        # calculate the maximum window length, and continue moving right.
        # Important: At every point, the window from left to right contains
        # only unique characters.
        # TC: O(n), SC: O(n)

        left = right = 0

        n = len(s)

        d = defaultdict(int)

        res = 0

        # Iterate right over the string to expand the sliding window
        while right < n:

            # If the current character already exists in the window,
            # move left forward until the duplicate character is removed
            while d[s[right]] > 0:
                d[s[left]] -= 1
                left += 1

            # Add the current character to the window
            d[s[right]] += 1

            # Calculate the maximum length of the current valid window
            res = max(res, right - left + 1)

            # Move right to expand the window
            right += 1

        # Return the length of the longest substring without duplicates
        return res
