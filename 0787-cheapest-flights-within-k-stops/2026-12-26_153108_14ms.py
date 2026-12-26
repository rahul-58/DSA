# 787. Cheapest Flights Within K Stops  [Medium]
# Topics: Dynamic Programming, Depth-First Search, Breadth-First Search, Graph Theory, Heap (Priority Queue), Shortest Path
# Runtime: 14 ms (beats 55.56%) | Memory: 21.1 MB (beats 23.48%)
# Solved in 33 min
# Submitted: 2026-12-26 15:31
# https://leetcode.com/problems/cheapest-flights-within-k-stops/

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        
        # Approach: Use Dijkstra's algorithm with a min heap to find the cheapest
        # flight from src to dst while keeping track of the number of flights taken.
        # Since we have a constraint on the maximum number of stops, we cannot use
        # a regular 1D dist array. Reaching the same node with different numbers of
        # flights can result in different possible paths to the destination.
        # We use a 2D dist array where dist[stops][node] represents the minimum
        # cost to reach a particular node using exactly 'stops' flights.
        # Important: k stops means we can take at most k + 1 flights.
        # TC: O((k * m) * log(k * m))
        # - Building the adjacency list takes O(n + m) time, where m is the
        #   number of flights.
        # - Each state represents a (node, number of flights taken) combination.
        # - Since we can take at most k + 1 flights, there are O(n * k) possible
        #   states.
        # - Each state can explore up to the outgoing edges of its node.
        # - Across all states, we can process at most O(k * m) edges.
        # - Each successful relaxation can push an entry into the min heap,
        #   and heap operations take O(log(k * m)) time.
        # SC: O(n * k + m)
        # - The adjacency list requires O(n + m) space to store all nodes and edges.
        # - The 2D dist array requires O(n * k) space to store the minimum cost
        #   for every node and possible number of flights taken.
        # - The min heap can contain up to O(k * m) entries in the worst case.
        # - Therefore, the overall auxiliary space complexity is O(n * k + m).

        # Create an adjacency list to represent the graph
        adj = [[] for _ in range(n)]

        # Iterate over flights and populate the adjacency list
        for f, t, p in flights:
            adj[f].append((t, p))

        # Initialize min heap with (price, current node, flights taken)
        hp = [(0, src, 0)]

        # Initialize 2D distance array
        # Rows represent the number of flights taken (0 to k + 1)
        # Columns represent the nodes
        dist = [[float('inf')] * n for _ in range(k + 2)]

        # Initialize the cost of reaching src using 0 flights
        dist[0][src] = 0

        # Process nodes in increasing order of total flight cost
        while hp:

            pr, node, stops = heapq.heappop(hp)

            # Skip outdated heap entries
            if pr > dist[stops][node]:
                continue

            # If destination is reached, return the minimum cost
            if node == dst:
                return pr

            # Explore all neighboring nodes
            for nxt, price in adj[node]:

                # Ensure we do not exceed the maximum allowed flights
                # and only update if we find a cheaper path using this flight count
                if stops + 1 <= k + 1 and dist[stops + 1][nxt] > price + pr:

                    # Update the minimum cost to reach nxt using stops + 1 flights
                    dist[stops + 1][nxt] = price + pr

                    # Push the updated state into the min heap
                    heapq.heappush(hp, (dist[stops + 1][nxt], nxt, stops + 1))

        # Return -1 if no valid route to the destination exists
        return -1
