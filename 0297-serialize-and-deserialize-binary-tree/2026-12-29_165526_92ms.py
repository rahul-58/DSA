# 297. Serialize and Deserialize Binary Tree  [Hard]
# Topics: String, Tree, Depth-First Search, Breadth-First Search, Design, Binary Tree
# Runtime: 92 ms (beats 42.33%) | Memory: 22.6 MB (beats 30.91%)
# Solved in 9 min
# Submitted: 2026-12-29 16:55
# https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

# class Codec:

#     def serialize(self, root):
#         """Encodes a tree to a single string."""

#         # 1st Approach: Use BFS (Level Order Traversal) to serialize the binary tree.
#         # Traverse the tree level by level using a queue.
#         # Store each node's value in the result array.
#         # For null nodes, store "#" to preserve the tree structure.
#         # For every non-null node:
#         # - Add its value to the result.
#         # - Add both its left and right children to the queue.
#         # For null nodes, only add "#" without expanding further.
#         # Finally, convert the result array into a comma-separated string.
#         # TC: O(n)
#         # - Every non-null node is processed exactly once: O(n).
#         # - Every non-null node adds two children to the queue: O(n).
#         # - Overall time complexity: O(n).
#         # SC: O(n)
#         # - Queue can store O(n) nodes in the worst case.
#         # - Result array stores O(n) entries.
#         # - Overall space complexity: O(n).
#         # where n = total number of nodes in the tree.

#         # handle the edge case where the tree is empty
#         if not root:
#             return ""

#         # initialize a deque with the root node
#         q = deque([root])

#         # initialize the result array to store serialized values
#         res = []

#         # perform BFS until the queue becomes empty
#         while q:

#             # remove the leftmost node from the queue
#             node = q.popleft()

#             # if the current node is null, append "#"
#             if not node:
#                 res.append("#")

#             else:

#                 # append the current node's value to the result
#                 res.append(str(node.val))

#                 # add the left child to the queue
#                 q.append(node.left)

#                 # add the right child to the queue
#                 q.append(node.right)

#         # convert the result array into a comma-separated string
#         return ",".join(res)


#     def deserialize(self, data):
#         """Decodes your encoded data to tree."""

#         # 1st Approach: Use BFS (Level Order Traversal) to deserialize the binary tree.
#         # Split the serialized string into individual tokens.
#         # Create the root node using the first token.
#         # Initialize a queue with the root node.
#         # For every non-null parent node removed from the queue:
#         # - Read the next token and assign it as the left child if it is not "#".
#         # - Read the next token and assign it as the right child if it is not "#".
#         # - Add newly created non-null children to the queue.
#         # Null nodes are not added to the queue because they cannot have children.
#         # Continue until the queue becomes empty.
#         # TC: O(n)
#         # - Every non-null node is processed exactly once: O(n).
#         # - Every token is read exactly once: O(n).
#         # - Overall time complexity: O(n).
#         # SC: O(n)
#         # - Tokens array stores O(n) entries.
#         # - Queue can store O(n) nodes in the worst case.
#         # - Overall space complexity: O(n).
#         # where n = total number of nodes in the tree.

#         # handle the edge case where the serialized string is empty
#         if not data:
#             return None

#         # split the serialized string into individual tokens
#         tokens = data.split(',')

#         # create the root node using the first token
#         root = TreeNode(int(tokens[0]))

#         # initialize a deque with the root node
#         q = deque([root])

#         # initialize a pointer to track the current token
#         i = 1

#         # reconstruct the tree using BFS
#         while q:

#             # remove the front parent node from the queue
#             node = q.popleft()

#             # process the left child
#             left_val = tokens[i]
#             i += 1

#             # create the left child if it is not null
#             if left_val != "#":

#                 # create and attach the left child
#                 node.left = TreeNode(int(left_val))

#                 # add the left child to the queue
#                 q.append(node.left)

#             # process the right child
#             right_val = tokens[i]
#             i += 1

#             # create the right child if it is not null
#             if right_val != "#":

#                 # create and attach the right child
#                 node.right = TreeNode(int(right_val))

#                 # add the right child to the queue
#                 q.append(node.right)

#         # return the reconstructed binary tree
#         return root


class Codec:

    def serialize(self, root):

        # 2nd Approach: Use DFS (Preorder Traversal) to serialize the binary tree.
        # Traverse the tree in Root -> Left -> Right order.
        # Append each non-null node's value to the result array.
        # For null nodes, append "#" to preserve the tree structure.
        # For every non-null node:
        # - Append its value to the result.
        # - Recursively serialize its left subtree.
        # - Recursively serialize its right subtree.
        # Null nodes are represented using "#" and are not expanded further.
        # Finally, convert the result array into a comma-separated string.
        # TC: O(n)
        # - Every node is visited exactly once: O(n).
        # - Every null child is also represented once: O(n).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Result array stores O(n) entries.
        # - Recursion stack takes O(h) space.
        # - Overall space complexity: O(n).
        # where n = total number of nodes and h = height of the tree.

        # handle the edge case where the tree is empty
        if not root:
            return ""

        # initialize the result array to store serialized values
        res = []

        # define a recursive DFS function
        def dfs(node):

            # if the current node is None, append "#" and return
            if not node:
                res.append("#")
                return

            # append the current node's value to the result
            res.append(str(node.val))

            # recursively serialize the left subtree
            dfs(node.left)

            # recursively serialize the right subtree
            dfs(node.right)

        # start DFS from the root node
        dfs(root)

        # convert the result array into a comma-separated string
        return ",".join(res)


    def deserialize(self, data):

        # 2nd Approach: Use DFS (Preorder Traversal) to deserialize the binary tree.
        # Read the serialized tokens in Root -> Left -> Right order.
        # Maintain a pointer to track the current token.
        # For every token:
        # - If the token is "#", return None.
        # - Otherwise, create a new node using the token value.
        # - Recursively reconstruct the left subtree.
        # - Recursively reconstruct the right subtree.
        # Important:
        # Serialization and deserialization must follow the same traversal order.
        # TC: O(n)
        # - Every token is processed exactly once: O(n).
        # - Every non-null node is created exactly once: O(n).
        # - Overall time complexity: O(n).
        # SC: O(n)
        # - Tokens array stores O(n) entries.
        # - Recursion stack takes O(h) space.
        # - Overall space complexity: O(n).
        # where n = total number of nodes and h = height of the tree.

        # handle the edge case where the serialized string is empty
        if not data:
            return None

        # split the serialized string into individual tokens
        tokens = data.split(',')

        # initialize a pointer to track the current token
        i = 0

        # define a recursive DFS function to reconstruct the tree
        def dfs():

            nonlocal i

            # get the current token and move the pointer forward
            val = tokens[i]
            i += 1

            # if the token represents a null node, return None
            if val == '#':
                return None

            # create the current node using the token value
            node = TreeNode(int(val))

            # recursively reconstruct the left subtree
            node.left = dfs()

            # recursively reconstruct the right subtree
            node.right = dfs()

            # return the reconstructed node
            return node

        # start DFS reconstruction from the root
        return dfs()
