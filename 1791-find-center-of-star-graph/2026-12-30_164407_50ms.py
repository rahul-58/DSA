# 1791. Find Center of Star Graph  [Easy]
# Topics: Graph Theory
# Runtime: 50 ms (beats 19.33%) | Memory: 53.2 MB (beats 8.54%)
# Solved in 7 min
# Daily Challenge (2026-12-31)
# Submitted: 2026-12-30 16:44
# https://leetcode.com/problems/find-center-of-star-graph/

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        
        # 1st Approach: Use Degree Counting to find the center of a star graph.
        # Treat each node as a vertex and each edge as an undirected connection.
        # In a star graph, the center node is connected to every other node.
        # Therefore, the center node has a degree equal to the total number of edges.
        # Initialize a dictionary to track the degree of every node.
        # Iterate over all edges and increment the degree of both endpoints.
        # After calculating the degrees, iterate over the dictionary.
        # If a node's degree equals the total number of edges, that node is the center.
        # Return the center node when found.
        # If no such node is found, return -1.
        # TC: O(e)
        # - Initialize the degree dictionary: O(1).
        # - Iterate over all edges and update the degrees of both endpoints: O(e).
        # - Iterate over all unique nodes to find the center: O(v).
        # - In a star graph, the number of unique nodes is e + 1.
        # - Overall time complexity: O(e).
        # SC: O(v)
        # - Degree dictionary stores the degree of every unique node: O(v).
        # - Overall auxiliary space is O(v).
        # where v = number of unique nodes and e = len(edges).

        # create a dictionary to track the degree of every node
        degree = {}

        # iterate over all edges to calculate the degree of each node
        for edge in edges:

            # increment the degree of the first endpoint
            degree[edge[0]] = degree.get(edge[0], 0) + 1

            # increment the degree of the second endpoint
            degree[edge[1]] = degree.get(edge[1], 0) + 1

        # iterate over all nodes and their corresponding degrees
        for node, count in degree.items():

            # check if the current node is connected to every other node
            if count == len(edges):

                # return the center node
                return node

        # return -1 if no center node is found
        return -1
