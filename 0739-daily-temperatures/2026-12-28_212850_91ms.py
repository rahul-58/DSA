# 739. Daily Temperatures  [Medium]
# Topics: Array, Stack, Monotonic Stack
# Runtime: 91 ms (beats 64.97%) | Memory: 28.1 MB (beats 71.37%)
# Solved in 5 min
# Submitted: 2026-12-28 21:28
# https://leetcode.com/problems/daily-temperatures/

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        # 1st Approach: Use a Monotonic Decreasing Stack to find the
        # next warmer temperature for each day.
        # Initialize an answer array of size n with all values set to 0.
        # The answer array stores the number of days we need to wait
        # until a warmer temperature occurs.
        # Use a stack to store the indices of temperatures whose next
        # warmer temperature has not yet been found.
        # Maintain a monotonically decreasing stack of temperature values.
        # Iterate over the temperatures array using index i.
        # For every temperature, compare it with the temperature at the
        # index stored at the top of the stack.
        # If the current temperature is greater than the temperature at
        # the top index, it means the current day is the next warmer day
        # for the day represented by the top index.
        # Pop the index from the stack and update the answer array with
        # the difference between the current index and the popped index.
        # Continue popping while the current temperature is warmer than
        # the temperatures represented by the remaining stack indices.
        # Push the current index onto the stack because its next warmer
        # temperature has not yet been found.
        # If no warmer temperature exists for an index, its answer remains 0.
        # TC: O(n)
        # - Every index is pushed onto the stack exactly once: O(n).
        # - Every index is popped from the stack at most once: O(n).
        # - The while loop performs O(n) total operations across all iterations.
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Answer array requires O(n) space.
        # - Stack can store up to n indices: O(n).
        # - Overall auxiliary space complexity: O(n).
        # where n = len(temperatures).

        # get the length of the temperatures array
        n = len(temperatures)

        # initialize the answer array with 0
        ans = [0] * n

        # create a stack to store indices of unresolved temperatures
        st = []

        # iterate over the temperatures array
        for i in range(n):

            # check if the stack is not empty and the current temperature
            # is greater than the temperature at the index stored at the top
            while st and temperatures[st[-1]] < temperatures[i]:

                # remove the index whose next warmer temperature has been found
                t = st.pop()

                # calculate the number of days waited for a warmer temperature
                ans[t] = i - t

            # push the current index because its next warmer temperature
            # has not yet been found
            st.append(i)

        # return the answer array
        return ans
