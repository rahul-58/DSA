# 1235. Maximum Profit in Job Scheduling  [Hard]
# Topics: Array, Binary Search, Dynamic Programming, Sorting
# Runtime: 284 ms (beats 26.45%) | Memory: 32.6 MB (beats 94.52%)
# Solved in 12 min
# Submitted: 2026-12-27 19:39
# https://leetcode.com/problems/maximum-profit-in-job-scheduling/

class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        
        # Approach: Sort all jobs by their ending time and use Dynamic Programming
        # along with Binary Search to find the maximum profit without overlapping jobs.
        # For each job, we have two choices:
        # 1. Take the current job: Add its profit to the maximum profit obtained from
        #    all previous compatible jobs.
        # 2. Skip the current job: Keep the maximum profit obtained from the previous jobs.
        # Use Binary Search to find the last compatible job whose end time is <=
        # the start time of the current job.
        # dp[i] represents the maximum profit considering the first i jobs.
        # TC: O(n log n) - Creating jobs: O(n), Sorting: O(n log n), 
        # Binary Search: O(n log n), DP: O(n)
        # SC: O(n) - Jobs array: O(n), DP array: O(n)

        n = len(profit)

        jobs = []

        # Store each job as (endTime, startTime, profit)
        for i in range(n):
            jobs.append((endTime[i], startTime[i], profit[i]))

        # Sort jobs by their ending time
        jobs.sort()

        # Initialize DP array
        # dp[i] represents the maximum profit considering the first i jobs
        # dp[0] represents the maximum profit when considering 0 jobs
        dp = [0] * (n + 1)

        # Iterate over all jobs
        for i in range(1, n + 1):

            e, s, p = jobs[i - 1]

            # Binary Search to find the last compatible job
            left = 0
            right = i - 2
            prev = -1

            while left <= right:

                mid = left + (right - left) // 2

                # If the previous job ends before or when the current job starts,
                # it is compatible. Search further right for the last compatible job.
                if jobs[mid][0] <= s:
                    prev = mid
                    left = mid + 1

                # Otherwise, search the left half
                else:
                    right = mid - 1

            # Case 1: Take the current job
            # Add current profit to the maximum profit from compatible previous jobs
            # prev + 1 converts the job index into the number of jobs considered by DP
            take = p + dp[prev + 1]

            # Case 2: Skip the current job
            # Keep the maximum profit obtained from all previous jobs
            skip = dp[i - 1]

            # Store the maximum profit between taking and skipping the current job
            dp[i] = max(take, skip)

        # Return the maximum profit considering all n jobs
        return dp[n]
