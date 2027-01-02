# 1760. Minimum Limit of Balls in a Bag  [Medium]
# Topics: Array, Binary Search
# Runtime: 629 ms (beats 73.49%) | Memory: 30.3 MB (beats 48.99%)
# Solved in 81 min
# Submitted: 2027-01-01 21:02
# https://leetcode.com/problems/minimum-limit-of-balls-in-a-bag/

class Solution:
    def minimumSize(self, nums: List[int], maxOperations: int) -> int:

        # 1st Approach: Use Binary Search on Answer to find the minimum possible
        # maximum number of balls in any bag after performing at most maxOperations.
        # The answer represents the maximum number of balls allowed in each resulting bag.
        # Initialize the binary search boundaries as 1 and max(nums).
        # The minimum possible answer is 1 because every bag must contain at least one ball.
        # The maximum possible answer is max(nums) because we can choose not to split
        # any bag, making the largest original bag the maximum bag size.
        # For every mid value, check whether we can make every resulting bag contain
        # at most mid balls using at most maxOperations.
        # To achieve this, calculate the number of operations required for each bag.
        # For a bag containing num balls, the minimum number of operations required
        # to make every resulting bag contain at most mid balls is (num - 1) // mid.
        # This is because splitting one bag into k resulting bags requires k - 1 operations.
        # Accumulate the operations required across all bags.
        # If the required operations exceed maxOperations, mid is not feasible,
        # so increase the lower boundary to search for a larger maximum bag size.
        # Otherwise, mid is feasible, so try a smaller maximum bag size by reducing
        # the upper boundary.
        # When the binary search terminates, lo represents the minimum feasible answer.
        # TC: O(N * log M)
        # - Initialize the binary search boundaries: O(1).
        # - Each feasibility check traverses all N bags: O(N).
        # - Binary search performs O(log M) iterations.
        # - Overall time complexity: O(N * log M).
        # SC: O(1)
        # - Binary search uses a constant number of variables.
        # - The helper function uses a constant amount of extra space.
        # - No additional data structures are required.
        # - Overall auxiliary space is O(1).
        # where N = len(nums) and M = max(nums).

        # define a helper function to check whether mid is feasible
        def canSplit(nums, mid, maxOperations):

            # initialize the number of operations required
            operations = 0

            # iterate over all bags
            for num in nums:

                # calculate the number of operations required to make
                # every resulting bag contain at most mid balls
                operations += (num - 1) // mid

                # check if the required operations exceed the allowed limit
                if operations > maxOperations:

                    # return False because mid is not feasible
                    return False

            # return True if the required operations are within the allowed limit
            return True

        # initialize the binary search boundaries
        lo, hi = 1, max(nums)

        # perform binary search while the search space is not empty
        while lo <= hi:

            # calculate the middle value
            mid = lo + (hi - lo) // 2

            # check if mid is a feasible maximum bag size
            if canSplit(nums, mid, maxOperations):

                # mid is feasible, so search for a smaller maximum bag size
                hi = mid - 1

            else:

                # mid is not feasible, so search for a larger maximum bag size
                lo = mid + 1

        # return the minimum feasible maximum bag size
        return lo
