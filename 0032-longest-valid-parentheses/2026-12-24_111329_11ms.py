# 32. Longest Valid Parentheses  [Hard]
# Topics: String, Dynamic Programming, Stack, Bracket Sequences
# Runtime: 11 ms (beats 52.74%) | Memory: 20.4 MB (beats 44.64%)
# Submitted: 2026-12-24 11:13
# https://leetcode.com/problems/longest-valid-parentheses/

class Solution:
    def longestValidParentheses(self, s: str) -> int:
        
        # Approach: Use a Stack to store the indices of unmatched opening parentheses
        # and the indices of unmatched closing parentheses.
        # Initialize the stack with -1 as the base index to calculate valid substring lengths.
        # When we encounter an opening parenthesis, push its index onto the stack.
        # When we encounter a closing parenthesis, pop the stack.
        # If the stack becomes empty, push the current index as the new base index.
        # Otherwise, calculate the valid substring length using the difference between
        # the current index and the index at the top of the stack.
        # Important: The stack stores indices instead of characters so we can calculate
        # the length of continuous valid substrings.
        # TC: O(n) - Each index is pushed and popped at most once.
        # SC: O(n) - In the worst case, the stack can store all indices.

        st = [-1]

        res = 0

        # Iterate over the string with indices
        for i, ch in enumerate(s):

            # Push the index of an opening parenthesis
            if ch == '(':
                st.append(i)

            else:
                # Remove the last unmatched opening/base index
                st.pop()

                # If stack is empty, update the base index
                if not st:
                    st.append(i)

                else:
                    # Calculate the length of the current valid substring
                    res = max(res, i - st[-1])

        # Return the maximum valid substring length
        return res
