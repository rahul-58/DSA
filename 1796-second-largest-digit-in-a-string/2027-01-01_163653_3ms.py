# 1796. Second Largest Digit in a String  [Easy]
# Topics: Hash Table, String
# Runtime: 3 ms (beats 61.28%) | Memory: 19.5 MB (beats 17.16%)
# Solved in 8 min
# Daily Challenge (2027-01-02)
# Submitted: 2027-01-01 16:36
# https://leetcode.com/problems/second-largest-digit-in-a-string/

class Solution:
    def secondHighest(self, s: str) -> int:

        # 1st Approach: Use a Single Pass to find the second largest distinct digit.
        # Maintain two variables, first and second, to store the largest and
        # second largest distinct digits encountered so far.
        # Initially, set both variables to -1 because -1 represents the absence
        # of a valid digit.
        # Iterate over every character in the string.
        # If the current character is a digit, convert it into an integer.
        # If the current digit is greater than first, update second with first
        # and update first with the current digit.
        # Otherwise, if the current digit is smaller than first but greater
        # than second, update second with the current digit.
        # This ensures that duplicate digits are not considered.
        # Return second, which contains the second largest distinct digit.
        # TC: O(n)
        # - Iterate over every character in the string exactly once: O(n).
        # - Digit conversion and comparisons take O(1).
        # - Overall time complexity: O(n).
        # SC: O(1)
        # - Only two variables are used to maintain the largest digits.

        # initialize the largest and second largest distinct digits
        first, second = -1, -1

        # iterate over every character in the string
        for ch in s:

            # check if the current character is a digit
            if ch.isdigit():

                # convert the character into an integer
                n = int(ch)

                # check if the current digit is greater than the largest digit
                if n > first:

                    # update the second largest digit
                    second = first

                    # update the largest digit
                    first = n

                # check if the current digit is smaller than first
                # but greater than the second largest digit
                elif second < n < first:

                    # update the second largest digit
                    second = n

        # return the second largest distinct digit
        return second
