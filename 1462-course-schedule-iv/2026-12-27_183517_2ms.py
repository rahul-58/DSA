# 1462. Course Schedule IV  [Medium]
# Topics: Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort
# Runtime: 2 ms (beats 83.53%) | Memory: 19.8 MB (beats 35.55%)
# Solved in 7 min
# Submitted: 2026-12-27 18:35
# https://leetcode.com/problems/course-schedule-iv/

from collections import deque

class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:

        # # 1st Approach: Use BFS to check whether one course is a prerequisite of another.
        # # Treat each course as a node and each prerequisite as a directed edge.
        # # If [u, v] exists, it means course u must be completed before course v,
        # # so add a directed edge from u to v.
        # # For every query [u, v], perform BFS starting from course u to check
        # # whether course v is reachable.
        # # If v is reachable from u, then u is a prerequisite of v.
        # # Maintain a visited set during BFS to avoid processing the same course
        # # multiple times and prevent infinite traversal in case of cycles.
        # # If the destination course is found, return True; otherwise, return False.
        # # Important: Run BFS independently for every query because each query
        # # can have a different starting and destination course.
        # # TC: O(q * (n + e))
        # # - Initialize adjacency list: O(n).
        # # - Build adjacency list using prerequisites: O(e).
        # # - Each BFS visits at most n courses and explores at most e edges: O(n + e).
        # # - We perform BFS for all q queries: O(q * (n + e)).
        # # - Overall time complexity: O(n + e + q * (n + e)).
        # #   Simplified to O(q * (n + e)) for q >= 1.
        # # SC: O(n + e)
        # # - Adjacency list requires O(n + e) space.
        # # - Visited set requires O(n) space per BFS.
        # # - BFS queue can hold up to O(n) courses.
        # # - Overall auxiliary space: O(n + e).
        # # where n = numCourses, e = len(prerequisites), and q = len(queries).

        # n = numCourses

        # # variable to store the answers for all queries
        # res = []

        # # create a directed adjacency list
        # adj = [[] for _ in range(n)]

        # # iterate over prerequisites to build the directed graph
        # for u, v in prerequisites:

        #     # add a directed edge from prerequisite course u to course v
        #     adj[u].append(v)

        # # BFS to check whether course u is a prerequisite of course v
        # def bfs(u, v):

        #     # initialize the queue with the starting course
        #     q = deque([u])

        #     # keep track of visited courses
        #     vis = {u}

        #     # perform BFS until the queue becomes empty
        #     while q:

        #         # remove the leftmost course from the queue
        #         node = q.popleft()

        #         # check if we have reached the destination course
        #         if node == v:
        #             return True

        #         # explore all neighboring courses (dependent courses)
        #         for neighbor in adj[node]:

        #             # process only courses that have not been visited
        #             if neighbor not in vis:

        #                 # mark the course as visited
        #                 vis.add(neighbor)

        #                 # add the neighboring course to the queue
        #                 q.append(neighbor)

        #     # destination course is not reachable from course u
        #     return False

        # # process each query independently
        # for u, v in queries:

        #     # check whether course u is a prerequisite of course v
        #     res.append(bfs(u, v))

        # # return the answers for all queries
        # return res


        # 2nd Approach: Use DFS to check whether one course is a prerequisite of another.
        # Treat each course as a node and each prerequisite as a directed edge.
        # If [u, v] exists, it means course u must be completed before course v,
        # so add a directed edge from u to v.
        # For every query [u, v], perform DFS starting from course u to check
        # whether course v is reachable.
        # If v is reachable from u, then u is a prerequisite of v.
        # Maintain a visited set during DFS to avoid visiting the same course
        # multiple times and prevent infinite traversal in case of cycles.
        # If we reach the destination course, return True.
        # Otherwise, return False after exploring all reachable courses.
        # Important: We run DFS independently for every query because each query
        # can have a different starting and destination course.
        # TC: O(q * (n + e))
        # - Initialize adjacency list: O(n).
        # - Build adjacency list using prerequisites: O(e).
        # - Each DFS visits at most n courses and explores at most e edges: O(n + e).
        # - We perform DFS for all q queries: O(q * (n + e)).
        # - Overall time complexity: O(n + e + q * (n + e)).
        #   Simplified to O(q * (n + e)) for q >= 1.
        # SC: O(n + e)
        # - Adjacency list requires O(n + e) space.
        # - Visited set requires O(n) space per DFS.
        # - DFS recursion stack can take O(n) space in the worst case.
        # - Overall auxiliary space: O(n + e).
        # where n = numCourses, e = len(prerequisites), and q = len(queries).

        n = numCourses

        # variable to store the answers for all queries
        res = []

        # create a directed adjacency list
        adj = [[] for _ in range(n)]

        # iterate over prerequisites to build the directed graph
        for u, v in prerequisites:

            # add a directed edge from prerequisite course u to course v
            adj[u].append(v)

        # DFS to check whether course u is a prerequisite of course v
        def dfs(node, target, vis):

            # check if we have reached the destination course
            if node == target:
                return True

            # explore all neighboring courses (dependent courses)
            for neighbor in adj[node]:

                # process only courses that have not been visited
                if neighbor not in vis:

                    # mark the neighboring course as visited
                    vis.add(neighbor)

                    # continue DFS from the neighboring course
                    if dfs(neighbor, target, vis):
                        return True

            # destination course is not reachable from the starting course
            return False

        # process each query independently
        for u, v in queries:

            # initialize a separate visited set for every query
            vis = {u}

            # check whether course u is a prerequisite of course v
            res.append(dfs(u, v, vis))

        # return the answers for all queries
        return res
