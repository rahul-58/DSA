# 721. Accounts Merge  [Medium]
# Topics: Array, Hash Table, String, Depth-First Search, Breadth-First Search, Union-Find, Sorting
# Runtime: 51 ms (beats 29.2%) | Memory: 25 MB (beats 24.55%)
# Solved in 6 min
# Submitted: 2026-12-28 11:16
# https://leetcode.com/problems/accounts-merge/

from collections import defaultdict, deque

class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:

        # # 1st Approach: Use DFS to find connected components in an undirected graph.
        # # Treat every email as a node in the graph.
        # # Connect all emails belonging to the same account because they belong
        # # to the same person.
        # # If two accounts share at least one email, their emails become part
        # # of the same connected component.
        # # Build an adjacency list where each email is connected to the first
        # # email belonging to the same account.
        # # Maintain a mapping of each email to its corresponding account name.
        # # Iterate over all unique emails and perform DFS whenever an unvisited
        # # email is encountered.
        # # During DFS, collect all emails belonging to the same connected component.
        # # Sort the collected emails and append the corresponding account name.
        # # Each connected component represents one merged account.
        # # TC: O(N * K + E log E)
        # # - Build the adjacency list: O(N * K).
        # # - Build the email-to-name mapping: O(N * K).
        # # - DFS traversal visits every unique email and adjacency entry: O(E + N * K).
        # # - Sorting all connected components: O(E log E).
        # # - Overall time complexity: O(N * K + E log E).
        # # SC: O(N * K + E)
        # # - Adjacency list stores O(N * K) directed edges.
        # # - Email-to-name mapping requires O(E) space.
        # # - Visited set requires O(E) space.
        # # - DFS stack requires O(E) space in the worst case.
        # # - Result list requires O(E) space.
        # # - Overall auxiliary space: O(N * K + E).
        # # where N = number of accounts, K = maximum emails per account,
        # # and E = number of unique emails.

        # # create an adjacency list
        # graph = defaultdict(list)

        # # map each email to its corresponding account name
        # email_to_name = {}

        # # build the graph and email-to-name mapping
        # for account in accounts:

        #     # extract the account name
        #     name = account[0]

        #     # extract all emails belonging to the current account
        #     emails = account[1:]

        #     # map every email to its corresponding account name
        #     for email in emails:
        #         email_to_name[email] = name

        #     # connect all emails belonging to the current account
        #     first_email = emails[0]

        #     # create undirected edges between the first email and other emails
        #     for email in emails[1:]:

        #         # connect the first email to the current email
        #         graph[first_email].append(email)

        #         # connect the current email back to the first email
        #         graph[email].append(first_email)

        # # initialize the visited set
        # visited = set()

        # # initialize the result list
        # result = []

        # # iterate over all unique emails to find connected components
        # for email in email_to_name:

        #     # skip the email if it has already been visited
        #     if email in visited:
        #         continue

        #     # initialize the DFS stack with the current email
        #     stack = [email]

        #     # mark the starting email as visited
        #     visited.add(email)

        #     # store all emails belonging to the current connected component
        #     merged_emails = []

        #     # perform DFS until the stack becomes empty
        #     while stack:

        #         # remove the top email from the stack
        #         curr = stack.pop()

        #         # add the current email to the merged email list
        #         merged_emails.append(curr)

        #         # iterate over all neighboring emails
        #         for neighbor in graph[curr]:

        #             # process only unvisited neighbors
        #             if neighbor not in visited:

        #                 # mark the neighbor as visited
        #                 visited.add(neighbor)

        #                 # add the neighbor to the DFS stack
        #                 stack.append(neighbor)

        #     # sort all emails belonging to the current connected component
        #     merged_emails.sort()

        #     # append the account name followed by sorted emails
        #     result.append([email_to_name[email]] + merged_emails)

        # # return all merged accounts
        # return result


        # # 2nd Approach: Use BFS to find connected components in an undirected graph.
        # # Treat every email as a node in the graph.
        # # Connect all emails belonging to the same account because they belong
        # # to the same person.
        # # If two accounts share at least one email, their emails become part
        # # of the same connected component.
        # # Build an adjacency list where each email is connected to the first
        # # email belonging to the same account.
        # # Maintain a mapping of each email to its corresponding account name.
        # # Iterate over all unique emails and perform BFS whenever an unvisited
        # # email is encountered.
        # # Initially, add the starting email to the queue and mark it as visited.
        # # Process the queue by removing emails and exploring their neighbors.
        # # Add every unvisited neighbor to the queue and mark it as visited.
        # # Collect all emails belonging to the same connected component.
        # # Sort the collected emails and append the corresponding account name.
        # # Each connected component represents one merged account.
        # # TC: O(N * K + E log E)
        # # - Build the adjacency list: O(N * K).
        # # - Build the email-to-name mapping: O(N * K).
        # # - BFS traversal visits every unique email and adjacency entry: O(E + N * K).
        # # - Sorting all connected components: O(E log E).
        # # - Overall time complexity: O(N * K + E log E).
        # # SC: O(N * K + E)
        # # - Adjacency list stores O(N * K) directed edges.
        # # - Email-to-name mapping requires O(E) space.
        # # - Visited set requires O(E) space.
        # # - BFS queue requires O(E) space in the worst case.
        # # - Result list requires O(E) space.
        # # - Overall auxiliary space: O(N * K + E).
        # # where N = number of accounts, K = maximum emails per account,
        # # and E = number of unique emails.

        # # create an adjacency list
        # graph = defaultdict(list)

        # # map each email to its corresponding account name
        # email_to_name = {}

        # # build the graph and email-to-name mapping
        # for account in accounts:

        #     # extract the account name
        #     name = account[0]

        #     # extract all emails belonging to the current account
        #     emails = account[1:]

        #     # map every email to its corresponding account name
        #     for email in emails:
        #         email_to_name[email] = name

        #     # connect all emails belonging to the current account
        #     first_email = emails[0]

        #     # create undirected edges between the first email and other emails
        #     for email in emails[1:]:

        #         # connect the first email to the current email
        #         graph[first_email].append(email)

        #         # connect the current email back to the first email
        #         graph[email].append(first_email)

        # # initialize the visited set
        # visited = set()

        # # initialize the result list
        # result = []

        # # iterate over all unique emails to find connected components
        # for email in email_to_name:

        #     # skip the email if it has already been visited
        #     if email in visited:
        #         continue

        #     # create a queue to perform BFS
        #     q = deque()

        #     # add the starting email to the queue
        #     q.append(email)

        #     # mark the starting email as visited
        #     visited.add(email)

        #     # store all emails belonging to the current connected component
        #     merged_emails = []

        #     # perform BFS until the queue becomes empty
        #     while q:

        #         # remove the leftmost email from the queue
        #         curr = q.popleft()

        #         # add the current email to the merged email list
        #         merged_emails.append(curr)

        #         # iterate over all neighboring emails
        #         for neighbor in graph[curr]:

        #             # process only unvisited neighbors
        #             if neighbor not in visited:

        #                 # mark the neighbor as visited
        #                 visited.add(neighbor)

        #                 # add the neighbor to the queue
        #                 q.append(neighbor)

        #     # sort all emails belonging to the current connected component
        #     merged_emails.sort()

        #     # append the account name followed by sorted emails
        #     result.append([email_to_name[email]] + merged_emails)

        # # return all merged accounts
        # return result


        # 3rd Approach: Use Union Find (Disjoint Set Union) with
        # Path Compression and Union by Size to merge accounts.
        # Treat every unique email as a node in the graph.
        # Initially, every email belongs to its own connected component.
        # Maintain a parent map to identify the representative of each component.
        # Maintain a size map to track the number of emails in each component.
        # Maintain a mapping of each email to its corresponding account name.
        # For every account, union all emails with the first email.
        # This ensures that all emails belonging to the same account
        # are part of the same connected component.
        # If two accounts share an email, their corresponding components
        # are automatically merged through the shared email.
        # Use path compression to flatten the parent tree during find operations.
        # Use union by size to attach the smaller component to the larger component.
        # Finally, group emails based on their root representatives.
        # Sort the emails in each connected component and append the account name.
        # TC: O(N * K * alpha(E) + E log E)
        # - Initialize parent and size maps: O(E).
        # - Build email-to-name mapping: O(N * K).
        # - Perform at most N * K union operations: O(N * K * alpha(E)).
        # - Group emails by their root representatives: O(E * alpha(E)).
        # - Sort all emails across connected components: O(E log E).
        # - Overall time complexity: O(N * K * alpha(E) + E log E).
        # SC: O(E + N * K)
        # - Parent map requires O(E) space.
        # - Size map requires O(E) space.
        # - Email-to-name mapping requires O(E) space.
        # - Grouped emails and result require O(E) space.
        # - Overall auxiliary space is O(E + N * K).
        # where N = number of accounts, K = maximum emails per account,
        # E = number of unique emails, and alpha(E) is the inverse Ackermann function.

        # initialize the parent map
        parent = {}

        # initialize the size map
        size = {}

        # map each email to its corresponding account name
        email_to_name = {}

        # initialize parent, size, and email-to-name mappings
        for account in accounts:

            # extract the account name
            name = account[0]

            # iterate over all emails belonging to the current account
            for email in account[1:]:

                # initialize each email as its own parent if not already present
                if email not in parent:
                    parent[email] = email

                    # initialize the component size as 1
                    size[email] = 1

                # map the email to its corresponding account name
                email_to_name[email] = name

        # find the root representative using path compression
        def find(x):

            # recursively find the root parent
            if parent[x] != x:
                parent[x] = find(parent[x])

            # return the root representative
            return parent[x]

        # merge two components using union by size
        def union(x, y):

            # find the root representatives
            root_x = find(x)
            root_y = find(y)

            # return if both emails already belong to the same component
            if root_x == root_y:
                return

            # attach the smaller component to the larger component
            if size[root_x] < size[root_y]:

                # attach root_x under root_y
                parent[root_x] = root_y

                # update the size of the merged component
                size[root_y] += size[root_x]

            else:

                # attach root_y under root_x
                parent[root_y] = root_x

                # update the size of the merged component
                size[root_x] += size[root_y]

        # iterate over all accounts to merge their emails
        for account in accounts:

            # extract all emails belonging to the current account
            emails = account[1:]

            # use the first email as the reference email
            first_email = emails[0]

            # union the first email with all remaining emails
            for email in emails[1:]:

                # merge the connected components of both emails
                union(first_email, email)

        # group emails based on their root representatives
        merged_emails = defaultdict(list)

        # iterate over all unique emails
        for email in parent:

            # find the root representative of the current email
            root = find(email)

            # add the email to its corresponding connected component
            merged_emails[root].append(email)

        # initialize the result list
        result = []

        # iterate over all merged connected components
        for root, emails in merged_emails.items():

            # sort all emails belonging to the current component
            emails.sort()

            # get the account name using any email in the component
            name = email_to_name[emails[0]]

            # append the account name followed by sorted emails
            result.append([name] + emails)

        # return all merged accounts
        return result
