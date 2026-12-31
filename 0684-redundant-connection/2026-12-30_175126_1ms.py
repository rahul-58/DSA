# 684. Redundant Connection  [Medium]
# Topics: Depth-First Search, Breadth-First Search, Union-Find, Graph Theory
# Runtime: 1 ms (beats 85.35%) | Memory: 19.9 MB (beats 12.21%)
# Solved in 1 min
# Submitted: 2026-12-30 17:51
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


        # # 2nd Approach: Use BFS (Breadth-First Search) to detect a cycle in an
        # # undirected graph by checking whether a path already exists between
        # # the two endpoints of an edge before adding the edge.
        # # Treat each node as a vertex and each edge as an undirected connection.
        # # Initially, the adjacency list is empty because no edges have been added.
        # # Iterate over the edges from left to right.
        # # For every edge [u, v], perform BFS to check whether node v is already
        # # reachable from node u in the existing graph.
        # # Use a queue to explore the graph level by level.
        # # Maintain a visited set to avoid processing the same node multiple times.
        # # If a path already exists between u and v, adding this edge will create
        # # a cycle because the two nodes are already connected.
        # # Return the current edge because it is the first edge that creates a cycle.
        # # Otherwise, add the undirected edge to the adjacency list and continue.
        # # Since we process edges from left to right, the first edge that creates
        # # a cycle is the last edge in the input that can be removed to restore the tree.
        # # TC: O(E * (V + E))
        # # - Initialize the adjacency list: O(V).
        # # - Build the graph by processing all edges: O(E).
        # # - For every edge, BFS may visit all vertices and edges: O(V + E).
        # # - BFS is performed at most E times: O(E * (V + E)).
        # # - Since E = V for this problem, the overall time complexity is O(V^2).
        # # SC: O(V + E)
        # # - Adjacency list requires O(V + E) space.
        # # - BFS queue can hold up to O(V) nodes.
        # # - Visited set requires O(V) space.
        # # - Overall auxiliary space is O(V + E).
        # # where V = number of nodes and E = len(edges).

        # n = len(edges)

        # # create an adjacency list to represent the undirected graph
        # adj = [[] for _ in range(n + 1)]

        # # define a BFS function to check whether target is reachable
        # def bfs(node, target):

        #     # create a deque to perform BFS
        #     q = deque([node])

        #     # maintain a visited set to avoid revisiting nodes
        #     vis = {node}

        #     # perform BFS until the queue becomes empty
        #     while q:

        #         # remove the leftmost node from the queue
        #         node = q.popleft()

        #         # check if the current node is the target
        #         if node == target:

        #             # return True because a path already exists
        #             return True

        #         # iterate over all neighbors of the current node
        #         for neighbor in adj[node]:

        #             # check if the neighbor has not been visited
        #             if neighbor not in vis:

        #                 # mark the neighbor as visited
        #                 vis.add(neighbor)

        #                 # add the neighbor to the queue
        #                 q.append(neighbor)

        #     # return False if the target cannot be reached
        #     return False

        # # iterate over all edges from left to right
        # for u, v in edges:

        #     # check if a path already exists between u and v
        #     if bfs(u, v):

        #         # return the current edge because it creates a cycle
        #         return [u, v]

        #     # add an undirected edge between u and v
        #     adj[u].append(v)
        #     adj[v].append(u)

        # # return an empty list if no redundant edge is found
        # return []


        # # 3rd Approach: Use Disjoint Set Union (DSU) with Path Compression
        # # and Union by Rank to detect a cycle in an undirected graph.
        # # Initially, treat every node as an individual disjoint set.
        # # Maintain a parent array to track the representative (root) of each set.
        # # Maintain a rank array to represent the approximate height of each set.
        # # Iterate over all edges from left to right.
        # # For every edge [u, v], find the root representatives of both nodes.
        # # Use Path Compression to make every visited node point directly to its root,
        # # which helps optimize future find operations.
        # # If both nodes have the same root, they already belong to the same set.
        # # Adding this edge will create a cycle, so return the current edge.
        # # Otherwise, merge the two disjoint sets using Union by Rank.
        # # Attach the root of the smaller-rank tree to the root of the larger-rank tree.
        # # If both trees have the same rank, attach one root to the other and
        # # increment the rank of the new root.
        # # Since we process edges from left to right, the first edge that connects
        # # two nodes already belonging to the same set is the redundant edge.
        # # TC: O(E * alpha(V)) approximately O(E)
        # # - Initialize parent and rank arrays: O(V).
        # # - Each find operation takes O(alpha(V)) amortized time with Path Compression.
        # # - Each union operation takes O(alpha(V)) amortized time with Union by Rank.
        # # - Process all E edges, performing two find operations per edge.
        # # - Overall time complexity: O(V + E * alpha(V)).
        # # - Since E = V for this problem, the overall time complexity is O(V).
        # # SC: O(V)
        # # - Parent array requires O(V) space.
        # # - Rank array requires O(V) space.
        # # - Overall auxiliary space is O(V).
        # # where V = number of nodes, E = len(edges), and alpha(V) is the
        # # inverse Ackermann function, which grows extremely slowly.

        # n = len(edges)

        # # initialize the parent array so every node is its own parent
        # parent = [i for i in range(n + 1)]

        # # initialize the rank array to track the approximate height of each set
        # rank = [0] * (n + 1)

        # # define a find function to find the root representative of a node
        # def find(x):

        #     # check if the current node is not its own parent
        #     if parent[x] != x:

        #         # apply Path Compression by connecting the node directly to its root
        #         parent[x] = find(parent[x])

        #     # return the root representative of the current node
        #     return parent[x]

        # # define a union function to merge two disjoint sets
        # def union(u, v):

        #     # find the root representatives of both nodes
        #     pu, pv = find(u), find(v)

        #     # check if both nodes already belong to the same set
        #     if pu == pv:

        #         # return False because adding this edge would create a cycle
        #         return False

        #     # compare the ranks of both root representatives
        #     if rank[pu] < rank[pv]:

        #         # attach the smaller-rank tree to the larger-rank tree
        #         parent[pu] = pv

        #     elif rank[pu] > rank[pv]:

        #         # attach the smaller-rank tree to the larger-rank tree
        #         parent[pv] = pu

        #     else:

        #         # attach one root to the other when both ranks are equal
        #         parent[pv] = pu

        #         # increment the rank because the resulting tree height increases
        #         rank[pu] += 1

        #     # return True because the two disjoint sets were successfully merged
        #     return True

        # # iterate over all edges from left to right
        # for u, v in edges:

        #     # attempt to merge the two disjoint sets
        #     if not union(u, v):

        #         # return the current edge because it creates a cycle
        #         return [u, v]

        # # return an empty list if no redundant edge is found
        # return []


        # 4th Approach: Slight optimization of 3rd Approach
        # Use Disjoint Set Union (DSU) with Path Compression
        # to detect a cycle in an undirected graph.
        # Initially, treat every node as an individual disjoint set.
        # Maintain a parent array to track the representative (root) of each set.
        # Iterate over all edges from left to right.
        # For every edge [u, v], find the root representatives of both nodes.
        # Use Path Compression to make every visited node point directly to its root,
        # which helps optimize future find operations.
        # If both nodes have the same root, they already belong to the same set.
        # Adding this edge will create a cycle, so return the current edge.
        # Otherwise, merge the two disjoint sets by making the root of one set
        # point to the root of the other set.
        # Since we process edges from left to right, the first edge that connects
        # two nodes already belonging to the same set is the redundant edge.
        # TC: O(V + E * alpha(V)) approximately O(V + E).
        # - Initialize the parent array: O(V).
        # - Each find operation takes O(alpha(V)) amortized time with Path Compression.
        # - Each edge performs two find operations: O(alpha(V)) amortized.
        # - Process all E edges: O(E * alpha(V)).
        # - Overall time complexity: O(V + E * alpha(V)).
        # - Since E = V for this problem, the overall time complexity is O(V).
        # SC: O(V)
        # - Parent array requires O(V) space.
        # - Recursive find call stack requires up to O(V) space in the worst case.
        # - Overall auxiliary space is O(V).
        # where V = number of nodes, E = len(edges), and alpha(V) is the
        # inverse Ackermann function, which grows extremely slowly.

        n = len(edges)

        # initialize the parent array so every node is its own parent
        parent = list(range(n + 1))

        # define a find function to find the root representative of a node
        def find(x):

            # check if the current node is not its own parent
            if parent[x] != x:

                # apply Path Compression by connecting the node directly to its root
                parent[x] = find(parent[x])

            # return the root representative of the current node
            return parent[x]

        # iterate over all edges from left to right
        for u, v in edges:

            # find the root representatives of both nodes
            p1 = find(u)
            p2 = find(v)

            # check if both nodes already belong to the same set
            if p1 == p2:

                # return the current edge because it creates a cycle
                return [u, v]

            # merge the two disjoint sets by connecting one root to the other
            parent[p1] = p2

        # return an empty list if no redundant edge is found
        return []
