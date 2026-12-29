# 56. Merge Intervals  [Medium]
# Topics: Array, Sorting, Quicksort
# Runtime: 3 ms (beats 99.99%) | Memory: 22.4 MB (beats 79.44%)
# Submitted: 2026-12-28 17:09
# https://leetcode.com/problems/merge-intervals/

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        # 1st Approach: Use Sorting and a Greedy Algorithm to merge overlapping intervals.
        # Sort all intervals based on their starting times.
        # Initialize a result list and add the first interval to it.
        # Iterate over the remaining intervals and compare the starting time
        # of the current interval with the ending time of the last interval in res.
        # If the current interval starts before or at the ending time of the last
        # interval, the intervals overlap.
        # Merge the overlapping intervals by updating the ending time of the last
        # interval in res to the maximum of both ending times.
        # Otherwise, there is no overlap, so add the current interval to res.
        # Since intervals are sorted by their starting times, all overlapping
        # intervals will be merged into a single interval.
        # Finally, return the result list containing all merged intervals.
        # TC: O(n log n)
        # - Sorting intervals based on their starting times: O(n log n).
        # - Initializing the result list: O(1).
        # - Iterating over all intervals: O(n).
        # - Merging overlapping intervals takes O(1) per interval.
        # - Overall time complexity: O(n log n).
        # SC: O(n)
        # - Result list can contain up to n intervals: O(n).
        # - Sorting may require O(log n) auxiliary space depending on the
        #   sorting implementation.
        # - Overall auxiliary space complexity: O(n).

        n = len(intervals)

        # handle the edge case where there are no intervals
        if n == 0:
            return []

        # sort intervals based on their starting times
        intervals.sort(key=lambda x: x[0])

        # create a result list to store the merged intervals
        res = []

        # add the first interval to the result list
        res.append(intervals[0])

        # iterate over the remaining intervals
        for i in range(1, n):

            # compare the starting time of the current interval
            # with the ending time of the last interval in res
            if res[-1][1] >= intervals[i][0]:

                # overlapping intervals found, so merge them by updating
                # the ending time to the maximum of both ending times
                res[-1][1] = max(res[-1][1], intervals[i][1])

            else:

                # no overlap, so add the current interval to the result list
                res.append(intervals[i])

        # return the result list containing all merged intervals
        return res
