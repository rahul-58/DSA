# 210. Course Schedule II  [Medium]
# Topics: Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort
# Runtime: 2 ms (beats 89.98%) | Memory: 20.2 MB (beats 86.22%)
# Solved in 3 min
# Submitted: 2026-12-27 18:10
# https://leetcode.com/problems/course-schedule-ii/

from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        # 1st Approach: Use BFS-based Topological Sorting (Kahn's Algorithm) to find
        # a valid ordering of courses and detect cycles in the directed graph.
        # Treat each course as a node and each prerequisite as a directed edge.
        # If [u, v] exists, it means course v must be completed before course u,
        # so add a directed edge from v to u.
        # Calculate the indegree of every node, which represents the number of
        # prerequisites required to complete that course.
        # Initially, add all nodes with indegree 0 to the queue because they have
        # no prerequisites and can be completed immediately.
        # Perform BFS by removing a course from the queue and adding it to the result.
        # Decrease the indegree of all dependent courses because the current course
        # has been completed.
        # Whenever a dependent course reaches indegree 0, add it to the queue
        # because all its prerequisites have now been completed.
        # If all courses are processed, return the topological ordering.
        # Otherwise, a cycle exists, so return an empty list.
        # TC: O(v + e)
        # - Initialize adjacency list and indegree array: O(v).
        # - Build adjacency list and calculate indegrees: O(e).
        # - Initialize queue with nodes having indegree 0: O(v).
        # - BFS processes every node at most once: O(v).
        # - Every directed edge is processed exactly once: O(e).
        # - Overall time complexity: O(v + e).
        # SC: O(v + e)
        # - Adjacency list requires O(v + e) space.
        # - Indegree array requires O(v) space.
        # - BFS queue can hold up to O(v) nodes.
        # - Result array requires O(v) space.
        # - Overall auxiliary space is O(v + e).
        # where v = numCourses and e = len(prerequisites).

        n = numCourses

        # create an adjacency list
        adj = [[] for _ in range(n)]

        # calculate the indegree of every node
        indegree = [0] * n

        # variable to store the topological ordering of courses
        res = []

        # iterate over prerequisites to build the directed graph
        for u, v in prerequisites:

            # add a directed edge from prerequisite v to course u
            adj[v].append(u)

            # increment the indegree of course u
            indegree[u] += 1

        # create a deque to perform BFS
        q = deque()

        # add all nodes with indegree 0 to the queue
        for i in range(n):
            if indegree[i] == 0:
                q.append(i)

        # count the number of courses processed
        cnt = 0

        # perform BFS until the queue becomes empty
        while q:

            # remove the leftmost node from the queue
            node = q.popleft()

            # increment the count of processed courses
            cnt += 1

            # add the current course to the topological ordering
            res.append(node)

            # iterate over the neighbors (dependent courses) of the current node
            for neighbor in adj[node]:

                # decrease the indegree because the prerequisite is completed
                indegree[neighbor] -= 1

                # if indegree becomes 0, all prerequisites are completed
                if indegree[neighbor] == 0:

                    # add the course to the queue
                    q.append(neighbor)

        # check if all courses were processed
        # if yes, return the valid topological ordering
        if cnt == n:
            return res

        # if some courses were not processed, a cycle exists
        return []
