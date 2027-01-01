# 278. First Bad Version  [Easy]
# Topics: Binary Search, Interactive
# Runtime: 42 ms (beats 89.17%) | Memory: 19.3 MB (beats 5.27%)
# Solved in 9 min
# Daily Challenge (2027-01-01)
# Submitted: 2026-12-31 18:19
# https://leetcode.com/problems/first-bad-version/

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:

        # 1st Approach: Use Binary Search to find the first bad version.
        # The versions are numbered from 1 to n.
        # Once a version becomes bad, all subsequent versions are also bad.
        # Therefore, the versions follow a sorted pattern:
        # Good, Good, Good, ..., Bad, Bad, Bad.
        # Since the versions follow a monotonic pattern, we can use Binary Search
        # instead of checking every version sequentially.
        # Initialize the search boundaries with lo = 1 and hi = n.
        # Calculate the middle version and check whether it is bad using
        # the isBadVersion API.
        # If the middle version is bad, it could be the first bad version.
        # Store it as a potential answer and continue searching the left half
        # to check whether an earlier bad version exists.
        # If the middle version is good, the first bad version must be
        # somewhere in the right half, so move the left boundary forward.
        # Continue narrowing the search range until lo > hi.
        # At this point, lo represents the first bad version.
        # Return lo as the final answer.
        # TC: O(log n)
        # - Initialize the search boundaries: O(1).
        # - Calculate the middle version in each iteration: O(1).
        # - Each iteration eliminates approximately half of the remaining
        #   search space.
        # - Binary Search performs at most O(log n) iterations.
        # - Each isBadVersion API call takes O(1).
        # - Overall time complexity: O(log n).
        # SC: O(1)
        # - Only two variables are used to maintain the search boundaries.
        # - The middle version is stored in a single variable.
        # - No additional data structures are required.
        # - Overall auxiliary space is O(1).
        # where n = total number of versions.

        # initialize the binary search boundaries
        lo, hi = 1, n

        # perform binary search while the search range is valid
        while lo <= hi:

            # calculate the middle version
            mid = (lo + hi) // 2

            # check whether the middle version is bad
            if isBadVersion(mid):

                # the middle version could be the first bad version
                # continue searching the left half for an earlier bad version
                hi = mid - 1

            else:

                # the middle version is good
                # the first bad version must be somewhere in the right half
                lo = mid + 1

        # return the first bad version
        # when the loop terminates, lo points to the first bad version
        return lo
