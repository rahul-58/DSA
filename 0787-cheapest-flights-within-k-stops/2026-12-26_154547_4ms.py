# 787. Cheapest Flights Within K Stops  [Medium]
# Topics: Dynamic Programming, Depth-First Search, Breadth-First Search, Graph Theory, Heap (Priority Queue), Shortest Path
# Runtime: 4 ms (beats 81.78%) | Memory: 20.4 MB (beats 54.43%)
# Solved in 14 min
# Submitted: 2026-12-26 15:45
# https://leetcode.com/problems/cheapest-flights-within-k-stops/

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        
        # # 1st Approach: Use Dijkstra's algorithm with a min heap to find the cheapest
        # # flight from src to dst while keeping track of the number of flights taken.
        # # Since we have a constraint on the maximum number of stops, we cannot use
        # # a regular 1D dist array. Reaching the same node with different numbers of
        # # flights can result in different possible paths to the destination.
        # # We use a 2D dist array where dist[stops][node] represents the minimum
        # # cost to reach a particular node using exactly 'stops' flights.
        # # Important: k stops means we can take at most k + 1 flights.
        # # TC: O((k * m) * log(k * m))
        # # - Building the adjacency list takes O(n + m) time, where m is the
        # #   number of flights.
        # # - Each state represents a (node, number of flights taken) combination.
        # # - Since we can take at most k + 1 flights, there are O(n * k) possible
        # #   states.
        # # - Each state can explore up to the outgoing edges of its node.
        # # - Across all states, we can process at most O(k * m) edges.
        # # - Each successful relaxation can push an entry into the min heap,
        # #   and heap operations take O(log(k * m)) time.
        # # SC: O(n * k + m)
        # # - The adjacency list requires O(n + m) space to store all nodes and edges.
        # # - The 2D dist array requires O(n * k) space to store the minimum cost
        # #   for every node and possible number of flights taken.
        # # - The min heap can contain up to O(k * m) entries in the worst case.
        # # - Therefore, the overall auxiliary space complexity is O(n * k + m).

        # # Create an adjacency list to represent the graph
        # adj = [[] for _ in range(n)]

        # # Iterate over flights and populate the adjacency list
        # for f, t, p in flights:
        #     adj[f].append((t, p))

        # # Initialize min heap with (price, current node, flights taken)
        # hp = [(0, src, 0)]

        # # Initialize 2D distance array
        # # Rows represent the number of flights taken (0 to k + 1)
        # # Columns represent the nodes
        # dist = [[float('inf')] * n for _ in range(k + 2)]

        # # Initialize the cost of reaching src using 0 flights
        # dist[0][src] = 0

        # # Process nodes in increasing order of total flight cost
        # while hp:

        #     pr, node, stops = heapq.heappop(hp)

        #     # Skip outdated heap entries
        #     if pr > dist[stops][node]:
        #         continue

        #     # If destination is reached, return the minimum cost
        #     if node == dst:
        #         return pr

        #     # Explore all neighboring nodes
        #     for nxt, price in adj[node]:

        #         # Ensure we do not exceed the maximum allowed flights
        #         # and only update if we find a cheaper path using this flight count
        #         if stops + 1 <= k + 1 and dist[stops + 1][nxt] > price + pr:

        #             # Update the minimum cost to reach nxt using stops + 1 flights
        #             dist[stops + 1][nxt] = price + pr

        #             # Push the updated state into the min heap
        #             heapq.heappush(hp, (dist[stops + 1][nxt], nxt, stops + 1))

        # # Return -1 if no valid route to the destination exists
        # return -1


        # 2nd Approach: Use BFS to explore possible paths from src to dst,
        # processing paths level by level based on the number of flights taken.
        # Each BFS level represents one additional flight.
        # We maintain a dist array where dist[node] represents the cheapest
        # cost found so far to reach that node using at most the current number
        # of flights.
        # Important: We use a temporary copy of dist for every BFS level.
        # This ensures that updates made during the current level are not used
        # by other paths in the same level. This prevents accidentally taking
        # more than k + 1 flights.
        # TC: O(n + (k + 1) * m)
        # - Building the adjacency list takes O(n + m) time, where m is the
        #   number of flights.
        # - We process at most k + 1 BFS levels since k stops allow at most
        #   k + 1 flights.
        # - At each level, we iterate through the outgoing edges of reachable
        #   nodes. Across all nodes, this takes at most O(m) time.
        # - Therefore, the BFS traversal takes O((k + 1) * m) time.
        # SC: O(n + m)
        # - The adjacency list requires O(n + m) space.
        # - The dist and temp arrays each require O(n) space.
        # - The BFS queue can contain up to O(m) entries in the worst case.
        # - Therefore, the overall space complexity is O(n + m).

        # Create an adjacency list to represent the graph
        adj = [[] for _ in range(n)]

        # Iterate over flights and populate the adjacency list
        for f, t, p in flights:
            adj[f].append((t, p))

        # Initialize the distance array
        dist = [float('inf')] * n
        dist[src] = 0

        # Initialize BFS queue with (current node, current price)
        q = deque([(src, 0)])

        # Process at most k + 1 levels (flights)
        for _ in range(k + 1):

            # Create a temporary copy to avoid using updates from the same level
            temp = dist.copy()

            # Process all nodes at the current BFS level
            for _ in range(len(q)):

                node, pr = q.popleft()

                # Explore all neighboring nodes
                for nxt, price in adj[node]:

                    # Calculate the new total price
                    new_price = pr + price

                    # Update if we find a cheaper path
                    if new_price < temp[nxt]:

                        temp[nxt] = new_price

                        # Add the neighboring node to the queue
                        q.append((nxt, new_price))

            # Update dist after completing the current BFS level
            dist = temp

        # Return the cheapest price if destination is reachable
        return dist[dst] if dist[dst] != float('inf') else -1
