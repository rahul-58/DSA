# 1944. Number of Visible People in a Queue  [Hard]
# Topics: Array, Stack, Monotonic Stack
# Runtime: 104 ms (beats 12.44%) | Memory: 34.5 MB (beats 7.85%)
# Solved in 47 min
# Submitted: 2027-01-01 18:48
# https://leetcode.com/problems/number-of-visible-people-in-a-queue/

class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:

        # 1st Approach: Use a Monotonic Decreasing Stack to calculate the number
        # of people each person can see to their right.
        # Traverse the heights array from left to right.
        # Treat each index as a person and maintain a stack of indices representing
        # people whose visibility count is not yet fully determined.
        # Maintain the stack in decreasing order of heights.
        # For every current person, compare their height with the height of the
        # person at the top of the stack.
        # If the current person is taller, pop the person from the stack because
        # the current person is visible to that person.
        # Increment the visibility count of every popped person.
        # Continue popping until the stack becomes empty or the person at the top
        # is taller than or equal to the current person.
        # If the stack is not empty, the person at the top is taller than the current
        # person. The current person is visible to them because all people between
        # them have already been removed from the stack, and the current person is
        # the first person they can see who is shorter than them.
        # Increment the visibility count of the person at the top.
        # Push the current person's index onto the stack.
        # After processing all people, return the visibility count array.
        # TC: O(n)
        # - Initialize the result array: O(n).
        # - Traverse the heights array exactly once: O(n).
        # - Every index is pushed onto the stack exactly once: O(n).
        # - Every index is popped from the stack at most once: O(n).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Result array requires O(n) space.
        # - Monotonic decreasing stack requires O(n) space in the worst case.
        # - Overall auxiliary space is O(n).
        # where n = len(heights).

        n = len(heights)

        # initialize the result array to store the visibility count of each person
        res = [0] * n

        # create a stack to maintain indices of people in decreasing order of heights
        stack = []

        # iterate over the heights array from left to right
        for i in range(n):

            # pop all people who are shorter than the current person
            while stack and heights[i] > heights[stack[-1]]:

                # remove the index of the shorter person from the stack
                idx = stack.pop()

                # increment the visibility count of the popped person
                # because the current person is visible to them
                res[idx] += 1

            # check if there is a person remaining in the stack
            if stack:

                # the person at the top is taller than the current person
                # all people between them have already been removed from the stack
                # therefore, the current person is visible to the person at the top
                res[stack[-1]] += 1

            # push the current person's index onto the stack
            stack.append(i)

        # return the visibility count array
        return res
