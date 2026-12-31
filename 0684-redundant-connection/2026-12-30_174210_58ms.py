# 684. Redundant Connection  [Medium]
# Topics: Depth-First Search, Breadth-First Search, Union-Find, Graph Theory
# Runtime: 58 ms (beats 9.48%) | Memory: 20 MB (beats 9.95%)
# Solved in 7 min
# Submitted: 2026-12-30 17:42
# https://leetcode.com/problems/redundant-connection/

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        # # 1st Approach: Use DFS (Depth-First Search) to detect a cycle in an
        # # undirected graph by checking whether a path already exists between
        # # the two endpoints of an edge before adding the edge.
        # # Treat each node as a vertex and each edge as an undirected connection.
        # # Initially, the adjacency list is empty because no edges have been added.
        # # Iterate over the edges from left to right.
        # # For every edge [u, v], perform DFS to check whether node v is already
        # # reachable from node u in the existing graph.
        # # Maintain a visited array to avoid visiting the same node multiple times.
        # # If a path already exists between u and v, adding this edge will create
        # # a cycle because the two nodes are already connected.
        # # Return the current edge because it is the edge that creates the cycle.
        # # Otherwise, add the undirected edge to the adjacency list and continue.
        # # Since we process edges from left to right, the first edge that creates
        # # a cycle is the last edge in the input that can be removed to restore the tree.
        # # TC: O(E * (V + E))
        # # - Initialize the adjacency list: O(V).
        # # - Build the graph by processing all edges: O(E).
        # # - For every edge, DFS may visit all vertices and edges: O(V + E).
        # # - DFS is performed at most E times: O(E * (V + E)).
        # # - Since E = V for this problem, the overall time complexity is O(V^2).
        # # SC: O(V + E)
        # # - Adjacency list requires O(V + E) space.
        # # - Visited array requires O(V) space.
        # # - Recursive DFS call stack can require up to O(V) space.
        # # - Overall auxiliary space is O(V + E).
        # # where V = number of nodes and E = len(edges).

        # n = len(edges)

        # # create an adjacency list to represent the undirected graph
        # adj = [[] for _ in range(n + 1)]

        # # define a recursive DFS function to check whether target is reachable
        # def dfs(node, target, visited):

        #     # check if the current node is the target
        #     if node == target:

        #         # return True because a path already exists
        #         return True

        #     # mark the current node as visited
        #     visited[node] = True

        #     # iterate over all neighbors of the current node
        #     for neighbor in adj[node]:

        #         # check if the neighbor has not been visited
        #         if not visited[neighbor]:

        #             # recursively search for the target from the neighbor
        #             if dfs(neighbor, target, visited):

        #                 # return True if the target is reachable
        #                 return True

        #     # return False if the target cannot be reached
        #     return False

        # # iterate over all edges from left to right
        # for u, v in edges:

        #     # create a visited array for the current DFS traversal
        #     visited = [False] * (n + 1)

        #     # check if a path already exists between u and v
        #     if dfs(u, v, visited):

        #         # return the current edge because it creates a cycle
        #         return [u, v]

        #     # add an undirected edge between u and v
        #     adj[u].append(v)
        #     adj[v].append(u)

        # # return an empty list if no redundant edge is found
        # return []


        # 2nd Approach: Use BFS (Breadth-First Search) to detect a cycle in an
        # undirected graph by checking whether a path already exists between
        # the two endpoints of an edge before adding the edge.
        # Treat each node as a vertex and each edge as an undirected connection.
        # Initially, the adjacency list is empty because no edges have been added.
        # Iterate over the edges from left to right.
        # For every edge [u, v], perform BFS to check whether node v is already
        # reachable from node u in the existing graph.
        # Use a queue to explore the graph level by level.
        # Maintain a visited set to avoid processing the same node multiple times.
        # If a path already exists between u and v, adding this edge will create
        # a cycle because the two nodes are already connected.
        # Return the current edge because it is the first edge that creates a cycle.
        # Otherwise, add the undirected edge to the adjacency list and continue.
        # Since we process edges from left to right, the first edge that creates
        # a cycle is the last edge in the input that can be removed to restore the tree.
        # TC: O(E * (V + E))
        # - Initialize the adjacency list: O(V).
        # - Build the graph by processing all edges: O(E).
        # - For every edge, BFS may visit all vertices and edges: O(V + E).
        # - BFS is performed at most E times: O(E * (V + E)).
        # - Since E = V for this problem, the overall time complexity is O(V^2).
        # SC: O(V + E)
        # - Adjacency list requires O(V + E) space.
        # - BFS queue can hold up to O(V) nodes.
        # - Visited set requires O(V) space.
        # - Overall auxiliary space is O(V + E).
        # where V = number of nodes and E = len(edges).

        n = len(edges)

        # create an adjacency list to represent the undirected graph
        adj = [[] for _ in range(n + 1)]

        # define a BFS function to check whether target is reachable
        def bfs(node, target):

            # create a deque to perform BFS
            q = deque([node])

            # maintain a visited set to avoid revisiting nodes
            vis = {node}

            # perform BFS until the queue becomes empty
            while q:

                # remove the leftmost node from the queue
                node = q.popleft()

                # check if the current node is the target
                if node == target:

                    # return True because a path already exists
                    return True

                # iterate over all neighbors of the current node
                for neighbor in adj[node]:

                    # check if the neighbor has not been visited
                    if neighbor not in vis:

                        # mark the neighbor as visited
                        vis.add(neighbor)

                        # add the neighbor to the queue
                        q.append(neighbor)

            # return False if the target cannot be reached
            return False

        # iterate over all edges from left to right
        for u, v in edges:

            # check if a path already exists between u and v
            if bfs(u, v):

                # return the current edge because it creates a cycle
                return [u, v]

            # add an undirected edge between u and v
            adj[u].append(v)
            adj[v].append(u)

        # return an empty list if no redundant edge is found
        return []
