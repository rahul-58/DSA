# 76. Minimum Window Substring  [Hard]
# Topics: Hash Table, String, Sliding Window
# Runtime: 126 ms (beats 31.86%) | Memory: 19.6 MB (beats 69.76%)
# Solved in 306 min
# Submitted: 2026-12-28 17:02
# https://leetcode.com/problems/minimum-window-substring/

from collections import defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        # Approach: Use Sliding Window + HashMap to find the minimum
        # window substring containing all characters of t with their
        # required frequencies.
        # Create a frequency map to store the frequency of every character in t.
        # required represents the number of unique characters in t.
        # Use two pointers (left and right) to maintain a sliding window.
        # Expand the window by moving the right pointer and update the frequency
        # of the current character in the window frequency map.
        # Whenever the frequency of a character in the window matches its
        # required frequency in t, increment formed.
        # formed represents the number of unique characters whose required
        # frequencies have been satisfied in the current window.
        # Once formed == required, the current window contains all characters
        # of t with their required frequencies.
        # Now shrink the window by moving the left pointer to find a smaller
        # valid window.
        # Before shrinking, update the minimum window length and substring.
        # Whenever removing a character causes its frequency to become less
        # than its required frequency, decrement formed.
        # Continue expanding and shrinking until the entire string is processed.
        # TC: O(N + M)
        # - Build frequency map of t: O(M).
        # - Expand the right pointer across s: O(N).
        # - Shrink the left pointer across s: O(N).
        # - Each character is added and removed from the window at most once.
        # - Overall time complexity: O(N + M).
        # SC: O(N + M)
        # - Frequency map of t requires O(M) space.
        # - Window frequency map requires O(N) space in the worst case.
        # - Minimum window substring requires O(N) space.
        # - Overall auxiliary space: O(N + M).
        # where N = length of s and M = length of t.

        # if s is empty or t is empty or t is longer than s, return "" 
        if not s or not t or len(t) > len(s):
            return ""

        # create a frequency map for characters in t
        t_freq = defaultdict(int)

        # calculate the frequency of every character in t
        for char in t:
            t_freq[char] += 1

        # get the number of unique characters in t
        required = len(t_freq)

        # initialize the two pointers
        left, right = 0, 0

        # initialize the frequency map for the current window
        window_freq = defaultdict(int)

        # track the number of unique characters whose required
        # frequencies are satisfied in the current window
        formed = 0

        # initialize the minimum window length
        min_len = float('inf')

        # initialize the minimum window substring
        min_window = ""

        # expand the window until the right pointer reaches the end of s
        while right < len(s):

            # get the character at the right pointer
            char = s[right]

            # add the current character to the window frequency map
            window_freq[char] += 1

            # check if the required frequency of the current character is satisfied
            if char in t_freq and window_freq[char] == t_freq[char]:

                # increment formed because one unique character is now satisfied
                formed += 1

            # shrink the window while all required character frequencies are satisfied
            while left <= right and formed == required:

                # calculate the current window length
                window_len = right - left + 1

                # update the minimum window if the current window is smaller
                if window_len < min_len:

                    # update the minimum window length
                    min_len = window_len

                    # store the current minimum window substring
                    min_window = s[left:right + 1]

                # get the character at the left pointer
                left_char = s[left]

                # remove the leftmost character from the current window
                window_freq[left_char] -= 1

                # check if removing the character violates its required frequency
                if (left_char in t_freq and
                    window_freq[left_char] < t_freq[left_char]):

                    # decrement formed because one unique character
                    # no longer satisfies its required frequency
                    formed -= 1

                # move the left pointer to shrink the window
                left += 1

            # move the right pointer to expand the window
            right += 1

        # return the minimum window substring
        return min_window
