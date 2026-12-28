# 354. Russian Doll Envelopes  [Hard]
# Topics: Array, Binary Search, Dynamic Programming, Sorting, Longest Increasing Subsequence
# Runtime: 102 ms (beats 98.37%) | Memory: 54.8 MB (beats 45.55%)
# Solved in 4 min
# Submitted: 2026-12-28 15:15
# https://leetcode.com/problems/russian-doll-envelopes/

class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:

        # n = len(envelopes)

        # # 1st Approach: Use Sorting + Dynamic Programming (Tabulation)
        # # to find the maximum number of envelopes that can be nested.
        # # Each envelope is represented as [width, height].
        # # Sort the envelopes in ascending order based on width and height.
        # # Create a DP array where dp[i] represents the maximum number of
        # # envelopes that can be nested ending at the current envelope i.
        # # Initially, every dp[i] is initialized to 1 because every envelope
        # # can independently form a sequence of length 1.
        # # For every envelope i, iterate over all previous envelopes j.
        # # An envelope j can fit inside envelope i only if both its width
        # # and height are strictly smaller than those of envelope i.
        # # If both conditions are satisfied, we can extend the nesting
        # # sequence ending at envelope j by including envelope i.
        # # Update dp[i] with the maximum of its current value and dp[j] + 1.
        # # Finally, return the maximum value in the DP array.
        # # TC: O(n^2)
        # # - Sorting the envelopes takes O(n log n).
        # # - Initializing the DP array takes O(n).
        # # - The outer loop iterates n times.
        # # - The inner loop checks all previous envelopes: O(n^2).
        # # - Overall time complexity: O(n^2).
        # # SC: O(n)
        # # - DP array requires O(n) space.
        # # - Sorting may require additional implementation-dependent space.

        # # sort the envelopes in ascending order based on width and height
        # envelopes.sort()

        # # initialize the DP array with 1 because every envelope
        # # can independently form a nesting sequence of length 1
        # dp = [1] * n

        # # iterate over every envelope
        # for i in range(n):

        #     # iterate over all previous envelopes
        #     for j in range(i):

        #         # check if envelope j can fit inside envelope i
        #         # both width and height must be strictly smaller
        #         if envelopes[i][0] > envelopes[j][0] and envelopes[i][1] > envelopes[j][1]:

        #             # update the maximum number of nested envelopes
        #             # ending at the current envelope i
        #             dp[i] = max(dp[i], dp[j] + 1)

        # # return the maximum nesting sequence length
        # return max(dp) if dp else 0


        # # 2nd Approach: Use Sorting + Binary Search + Greedy (LIS)
        # # to find the maximum number of envelopes that can be nested.
        # # Each envelope is represented as [width, height].
        # # First, sort the envelopes by width in ascending order and height
        # # in descending order when widths are equal.
        # # Sorting heights in descending order for equal widths ensures that
        # # envelopes with the same width cannot be included together in the LIS.
        # # After sorting, we only need to find the Longest Increasing Subsequence
        # # (LIS) of the envelope heights.
        # # Maintain a temporary array called lis that stores the smallest
        # # possible tail elements for increasing subsequences of different lengths.
        # # For every envelope:
        # # 1. If its height is greater than the last element in lis, append it
        # #    because we can extend the increasing subsequence.
        # # 2. Otherwise, use Binary Search to find the first element in lis
        # #    that is greater than or equal to the current height.
        # # 3. Replace that element with the current height to maintain the
        # #    smallest possible tail for that subsequence length.
        # # The lis array does not necessarily represent the actual sequence
        # # of nested envelopes, but its length represents the maximum number
        # # of envelopes that can be nested.
        # # Finally, return the length of lis.
        # # TC: O(n log n)
        # # - Sorting the envelopes takes O(n log n).
        # # - Iterating over all n envelopes takes O(n).
        # # - Binary Search takes O(log n) for each envelope.
        # # - Overall time complexity: O(n log n).
        # # SC: O(n)
        # # - The lis array requires O(n) space.
        # # - Overall auxiliary space complexity: O(n).

        # # sort widths in ascending order and heights in descending order
        # envelopes.sort(key=lambda x: (x[0], -x[1]))

        # # create an array to maintain the smallest possible tail elements
        # lis = []

        # # iterate over the sorted envelopes
        # for width, height in envelopes:

        #     # if the current height is greater than the last element,
        #     # extend the increasing subsequence
        #     if not lis or height > lis[-1]:
        #         lis.append(height)

        #     else:

        #         # initialize binary search boundaries
        #         low = 0
        #         high = len(lis) - 1

        #         # find the first element greater than or equal to height
        #         while low <= high:

        #             mid = (low + high) // 2

        #             # if the middle element is greater than or equal to height,
        #             # search in the left half for an earlier valid position
        #             if lis[mid] >= height:
        #                 high = mid - 1

        #             # if the middle element is smaller than height,
        #             # search in the right half
        #             else:
        #                 low = mid + 1

        #         # low represents the first index where lis[low] >= height
        #         # replace that element with the current height
        #         lis[low] = height

        # # return the maximum number of nested envelopes
        # return len(lis)


        # # Ex Tracing: [[5, 5], [5, 3], [6, 5], [7, 8]]

        # # After sorting by width ascending and height descending:
        # # envelopes = [[5, 5], [5, 3], [6, 5], [7, 8]]

        # # When we process [5, 5]: subseq = [5]
        # # When we process [5, 3]: Replace 5 with 3, so subseq = [3]
        # # When we process [6, 5]: Append 5, so subseq = [3, 5]
        # # When we process [7, 8]: Append 8, so subseq = [3, 5, 8]

        # # The final length of subseq represents the maximum number
        # # of envelopes that can be nested.
        # # Therefore, the maximum number of Russian Doll Envelopes is 3.


        # 3rd Approach: Same as above but for Binary Search use bisect_left()
        # Use Sorting + Binary Search + Greedy (LIS)
        # to find the maximum number of envelopes that can be nested.
        # First, sort the envelopes by width in ascending order and height
        # in descending order when widths are equal.
        # Sorting heights in descending order for equal widths ensures that
        # envelopes with the same width cannot be included together in the LIS.
        # After sorting, we only need to find the Longest Increasing Subsequence
        # (LIS) of the envelope heights.
        # Maintain a temporary array called lis that stores the smallest
        # possible tail elements for increasing subsequences of different lengths.
        # For every envelope:
        # 1. If its height is greater than the last element in lis, append it.
        # 2. Otherwise, use bisect_left() to find the first element in lis
        #    that is greater than or equal to the current height.
        # 3. Replace that element with the current height to maintain the
        #    smallest possible tail for that subsequence length.
        # The lis array does not necessarily represent the actual sequence
        # of nested envelopes, but its length represents the maximum number
        # of envelopes that can be nested.
        # Finally, return the length of lis.
        # TC: O(n log n)
        # - Sorting the envelopes takes O(n log n).
        # - Iterating over all n envelopes takes O(n).
        # - bisect_left() takes O(log n) for each envelope.
        # - Overall time complexity: O(n log n).
        # SC: O(n)
        # - The lis array requires O(n) space.

        from bisect import bisect_left

        # sort widths in ascending order and heights in descending order
        envelopes.sort(key=lambda x: (x[0], -x[1]))

        # create an array to maintain the smallest possible tail elements
        lis = []

        # Ex Tracing: [[5, 5], [5, 3], [6, 5], [7, 8]]

        # After sorting by width ascending and height descending:
        # envelopes = [[5, 5], [5, 3], [6, 5], [7, 8]]

        # When we process [5, 5]: Append 5, so lis = [5]
        # When we process [5, 3]: Replace 5 with 3, so lis = [3]
        # When we process [6, 5]: Append 5, so lis = [3, 5]
        # When we process [7, 8]: Append 8, so lis = [3, 5, 8]

        # The final length of lis represents the maximum number
        # of envelopes that can be nested.
        # Therefore, the maximum number of Russian Doll Envelopes is 3.

        # iterate over the sorted envelopes
        for width, height in envelopes:

            # if the current height is greater than the last element,
            # extend the increasing subsequence
            if not lis or height > lis[-1]:
                lis.append(height)

            else:

                # find the index of the first element greater than or equal to height
                idx = bisect_left(lis, height)

                # replace that element with the current height
                # to maintain the smallest possible tail
                lis[idx] = height

        # return the maximum number of nested envelopes
        return len(lis)
