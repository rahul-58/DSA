# 207. Course Schedule  [Medium]
# Topics: Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort, Directed Acyclic Graph
# Runtime: 3 ms (beats 89.89%) | Memory: 20.4 MB (beats 59.6%)
# Solved in 5 min
# Submitted: 2026-12-27 17:55
# https://leetcode.com/problems/course-schedule/

from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # 1st Approach: Use BFS-based Topological Sorting (Kahn's Algorithm) to detect cycles
        # in the directed graph.
        # Treat each course as a node and each prerequisite as a directed edge.
        # If [u, v] exists, it means course v must be completed before course u,
        # so add a directed edge from v to u.
        # Calculate the indegree of every node, which represents the number of
        # prerequisites required to complete that course.
        # Initially, add all nodes with indegree 0 to the queue because they have
        # no prerequisites and can be completed immediately.
        # Process the queue using BFS, removing each completed course and decreasing
        # the indegree of its dependent courses.
        # Whenever a dependent course reaches indegree 0, add it to the queue.
        # If all courses are processed, the graph has no cycle and all courses
        # can be completed. Otherwise, a cycle exists and we return False.
        # TC: O(v + e)
        # - Initialize adjacency list and indegree array: O(v).
        # - Build adjacency list and calculate indegrees: O(e).
        # - Initialize queue with all nodes having indegree 0: O(v).
        # - BFS processes every node at most once: O(v).
        # - Every directed edge is processed exactly once: O(e).
        # - Overall time complexity: O(v + e).
        # SC: O(v + e)
        # - Adjacency list requires O(v + e) space.
        # - Indegree array requires O(v) space.
        # - BFS queue can hold up to O(v) nodes.
        # - Overall auxiliary space is O(v + e).
        # where v = numCourses and e = len(prerequisites).

        n = numCourses

        # create an adjacency list
        adj = [[] for _ in range(n)]

        # calculate the indegree of every node
        indegree = [0] * n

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

            # mark the current course as processed
            cnt += 1

            # iterate over the neighbors (dependent courses) of the current node
            for neighbor in adj[node]:

                # decrease the indegree because the prerequisite is completed
                indegree[neighbor] -= 1

                # if indegree becomes 0, all prerequisites are completed
                if indegree[neighbor] == 0:

                    # add the course to the queue
                    q.append(neighbor)

        # check if all courses were processed
        # if yes, the graph has no cycle and all courses can be completed
        return cnt == n
