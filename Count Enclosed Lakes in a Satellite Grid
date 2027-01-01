
# Count Enclosed Lakes in a Satellite Grid

**Difficulty:** Medium  
**Topics:** BFS, DFS, Flood Fill, Graphs, Matrix, Connected Components  
**Pattern:** BFS + Exterior Flood Fill  
**Companies:** Google (Interview Variation)

**Related LeetCode Problems:**
- [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/)
- [1254. Number of Closed Islands](https://leetcode.com/problems/number-of-closed-islands/)
- [1020. Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/)
- [130. Surrounded Regions](https://leetcode.com/problems/surrounded-regions/)

---

## 1. Problem Statement

You are given a 2D binary grid representing a satellite image of a geographical area.

- `'1'` represents land.
- `'0'` represents water.

You are also given a starting coordinate `(sr, sc)` that belongs to a specific island.

Your task is to count the number of lakes enclosed within the selected island.

A lake is defined as a connected component of water that is completely surrounded by the selected island's land.

Water that can escape to the exterior through gaps in the island's boundary is NOT considered a lake.

Two cells are considered connected if they share an edge (up, down, left, or right).

Return the total number of enclosed lakes within the selected island.

### Example 1

**Input:**

```python
grid = [
    ['0', '0', '0', '0', '0', '0', '0'],
    ['0', '1', '1', '1', '1', '1', '0'],
    ['0', '1', '0', '0', '1', '1', '0'],
    ['0', '1', '0', '0', '1', '1', '0'],
    ['0', '1', '1', '1', '1', '1', '0'],
    ['0', '0', '0', '0', '0', '0', '0']
]

sr = 1
sc = 1
```

**Output:**

```python
1
```

**Explanation:**

- Starting from `(1, 1)`, identify the entire connected island using BFS.
- The island contains a bounding box from rows `1` to `4` and columns `1` to `5`.
- The four interior water cells are completely surrounded by the selected island.
- These four water cells form one connected component.
- Therefore, the total number of enclosed lakes is `1`.

### Example 2

**Input:**

```python
grid = [
    ['0', '0', '0', '0', '0', '0'],
    ['0', '1', '1', '1', '1', '0'],
    ['0', '1', '0', '0', '1', '0'],
    ['0', '1', '1', '0', '1', '0'],
    ['0', '1', '1', '1', '1', '0'],
    ['0', '0', '0', '0', '0', '0']
]

sr = 1
sc = 1
```

**Output:**

```python
2
```

**Explanation:**

- The selected island is identified using BFS.
- The two separated interior water components cannot reach the exterior.
- Each connected water component represents one lake.
- Therefore, the answer is `2`.

---

## 2. Approach: BFS + Exterior Flood Fill + Connected Components

Use three BFS traversals to identify the selected island, distinguish exterior water from enclosed water, and count the lakes.

### Step 1: Identify the selected island using BFS

- Start BFS from the given coordinate `(sr, sc)`.
- Explore all connected land cells using the four directions.
- Store all coordinates belonging to the selected island in a set.
- Calculate the minimum and maximum rows and columns to determine the tight bounding box of the selected island.

The bounding box helps us restrict our lake search to the region occupied by the selected island.

### Step 2: Flood-fill the exterior water

This is the most important part of the approach.

- Expand the island's bounding box by one cell in all four directions.
- This creates a virtual exterior region surrounding the island.
- Start BFS from a coordinate outside the selected island's bounding box.
- Explore neighboring water cells while treating land cells as barriers.
- Mark every reachable water cell as visited.

**Why do we do this?**

Because exterior water can reach water regions inside the island through gaps in its land boundary.

By flood-filling from outside, we identify all water components that are connected to the exterior.

Any water component that cannot be reached by this BFS is potentially an enclosed lake.

### Step 3: Count the remaining enclosed water components

- Traverse the original island's bounding box.
- Whenever we encounter an unvisited water cell, we have discovered a new enclosed lake.
- Increment the lake count.
- Start another BFS to explore the entire connected water component.
- Mark all its water cells as visited to avoid counting the same lake multiple times.

After processing the bounding box, return the total number of enclosed lakes.

---

## 3. Python Solution

```python
from collections import deque

class Solution:
    def countLakes(self, grid: List[List[str]], sr: int, sc: int) -> int:

        # 1st Approach: Use BFS and Exterior Flood Fill to count enclosed lakes
        # within a specific island.
        # Treat '1' as land and '0' as water.
        # First, use BFS starting from the given coordinate to identify
        # all connected land cells belonging to the selected island.
        # Store the selected island's coordinates in a set.
        # Calculate the minimum and maximum rows and columns to determine
        # the bounding box of the selected island.
        # Next, expand the bounding box by one cell in every direction
        # to create a virtual exterior region.
        # Start BFS from outside the selected island's bounding box.
        # Explore all neighboring water cells while treating land cells
        # as barriers.
        # Mark every exterior-reachable water cell as visited.
        # Water completely enclosed by land cannot be reached by this BFS.
        # Finally, traverse the original bounding box and identify
        # unvisited water components.
        # Whenever we encounter an unvisited water cell, use BFS to explore
        # its entire connected water component.
        # Increment the lake count once for each newly discovered
        # enclosed water component.
        # TC: O(m * n)
        # - Identify the selected island using BFS: O(m * n).
        # - Exterior flood fill visits each water cell at most once: O(m * n).
        # - Count enclosed water components: O(m * n).
        # - Overall time complexity: O(m * n).
        # SC: O(m * n)
        # - Selected island set requires O(m * n) space.
        # - Visited set requires O(m * n) space.
        # - BFS queues require O(m * n) space in the worst case.
        # where m = number of rows and n = number of columns.

        # get the number of rows and columns
        rows = len(grid)
        cols = len(grid[0])

        # traverse in four directions
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # Step 1: Identify the selected island using BFS.

        # initialize the set to store the selected island cells
        target_island = set()

        # create a queue to perform BFS
        queue = deque([(sr, sc)])

        # mark the starting land cell as visited
        target_island.add((sr, sc))

        # initialize the bounding box
        min_r = max_r = sr
        min_c = max_c = sc

        # perform BFS to explore the entire selected island
        while queue:

            # remove the leftmost cell from the queue
            curr_r, curr_c = queue.popleft()

            # update the minimum and maximum rows and columns
            min_r = min(min_r, curr_r)
            max_r = max(max_r, curr_r)
            min_c = min(min_c, curr_c)
            max_c = max(max_c, curr_c)

            # explore the four neighboring directions
            for dr, dc in dirs:

                # calculate the neighboring coordinates
                nr = curr_r + dr
                nc = curr_c + dc

                # check for out of bounds
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue

                # check if the neighboring cell is land and not visited
                if grid[nr][nc] == '1' and (nr, nc) not in target_island:

                    # mark the neighboring land cell as visited
                    target_island.add((nr, nc))

                    # add the neighboring cell to the queue
                    queue.append((nr, nc))

        # Step 2: Flood-fill the exterior water.

        # expand the bounding box by one cell in every direction
        pad_min_r = min_r - 1
        pad_max_r = max_r + 1
        pad_min_c = min_c - 1
        pad_max_c = max_c + 1

        # initialize the set to store visited exterior cells
        visited = set()

        # create a queue starting from outside the selected island
        ocean_queue = deque([(pad_min_r, pad_min_c)])

        # mark the starting exterior cell as visited
        visited.add((pad_min_r, pad_min_c))

        # perform BFS to explore all exterior-reachable cells
        while ocean_queue:

            # remove the leftmost cell from the queue
            curr_r, curr_c = ocean_queue.popleft()

            # explore the four neighboring directions
            for dr, dc in dirs:

                # calculate the neighboring coordinates
                nr = curr_r + dr
                nc = curr_c + dc

                # check if the neighboring cell is inside the padded bounding box
                if pad_min_r <= nr <= pad_max_r and pad_min_c <= nc <= pad_max_c:

                    # check if the neighboring cell has not been visited
                    if (nr, nc) not in visited:

                        # check if the neighboring cell is part of the original grid
                        if 0 <= nr < rows and 0 <= nc < cols:

                            # do not cross land cells
                            if grid[nr][nc] == '1':
                                continue

                        # mark the cell as visited
                        visited.add((nr, nc))

                        # add the neighboring cell to the queue
                        ocean_queue.append((nr, nc))

        # Step 3: Count the remaining enclosed water components.

        # initialize the number of enclosed lakes
        lakes = 0

        # traverse only the original island's bounding box
        for i in range(min_r, max_r + 1):
            for j in range(min_c, max_c + 1):

                # check if the current cell is water and not visited
                if grid[i][j] == '0' and (i, j) not in visited:

                    # increment the lake count
                    lakes += 1

                    # create a queue to explore the current lake
                    lake_queue = deque([(i, j)])

                    # mark the current cell as visited
                    visited.add((i, j))

                    # explore the entire connected water component
                    while lake_queue:

                        # remove the leftmost cell from the queue
                        curr_r, curr_c = lake_queue.popleft()

                        # explore the four neighboring directions
                        for dr, dc in dirs:

                            # calculate the neighboring coordinates
                            nr = curr_r + dr
                            nc = curr_c + dc

                            # check if the neighboring cell is inside the bounding box
                            if min_r <= nr <= max_r and min_c <= nc <= max_c:

                                # check if the neighboring cell is water and not visited
                                if grid[nr][nc] == '0' and (nr, nc) not in visited:

                                    # mark the neighboring water cell as visited
                                    visited.add((nr, nc))

                                    # add the neighboring cell to the queue
                                    lake_queue.append((nr, nc))

        # return the total number of enclosed lakes
        return lakes
```

---

## 4. Complexity Analysis

Let:
- `m` = number of rows.
- `n` = number of columns.

### Time Complexity: O(m * n)

- Identify the selected island using BFS: O(m * n).
- Exterior flood fill processes each reachable cell at most once: O(m * n).
- Traverse the bounding box to identify enclosed water components: O(m * n).
- Each enclosed water cell is visited only once during lake BFS.

Overall time complexity: **O(m * n)**.

### Space Complexity: O(m * n)

- `target_island` set: O(m * n).
- `visited` set: O(m * n).
- BFS queues: O(m * n) in the worst case.
- `dirs` array: O(1).

Overall auxiliary space complexity: **O(m * n)**.

---

## 5. Key Interview Takeaways

1. **Identify the target component first:** Use BFS to isolate the specific island rather than processing every island in the grid.

2. **Calculate the bounding box:** Track minimum and maximum row and column coordinates to restrict the search region.

3. **Think in reverse:** Instead of directly searching for enclosed lakes, start from the outside and flood-fill all water that can escape.

4. **Treat land as a barrier:** Exterior BFS must not cross land cells.

5. **Count connected components, not individual cells:** Each remaining unvisited water component represents exactly one lake.

### Core Pattern

`Identify Component → Find Bounding Box → Exterior Flood Fill → Count Unreachable Components`

This pattern is useful for grid problems involving enclosed regions, lakes, islands, and exterior connectivity.
