# 127. Word Ladder  [Hard]
# Topics: Hash Table, String, Breadth-First Search, Bidirectional Search
# Runtime: 293 ms (beats 44.81%) | Memory: 20.6 MB (beats 39.61%)
# Solved in 4 min
# Submitted: 2026-12-30 17:17
# https://leetcode.com/problems/word-ladder/

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        
        # Approach: Use BFS to find the shortest transformation sequence from
        # beginWord to endWord.
        # Treat each word as a node, where two words are connected if they
        # differ by exactly one character.
        # Starting from beginWord, generate all possible words by changing
        # one character at a time and check if they exist in wordList.
        # Use a queue to explore words level by level.
        # Maintain a visited set to avoid processing the same word multiple times.
        # Since BFS explores nodes level by level, the first time we reach
        # endWord, we have found the shortest transformation sequence.
        # TC: O(N * L * 26), SC: O(N * L)
        # N = number of words, L = length of each word.

        words = set(wordList)

        # If endWord is not in wordList, transformation is impossible
        if endWord not in words:
            return 0

        # Initialize BFS queue with beginWord and transformation length = 1
        queue = deque([(beginWord, 1)])

        # Maintain visited words to avoid revisiting them
        visited = {beginWord}

        # Iterate while there are words left to explore
        while queue:

            word, steps = queue.popleft()

            # If we reach endWord, return the transformation sequence length
            if word == endWord:
                return steps

            # Try changing each character in the current word
            for i in range(len(word)):

                # Try all possible lowercase English characters
                for c in "abcdefghijklmnopqrstuvwxyz":

                    # Generate a new word by replacing character at index i
                    new_word = word[:i] + c + word[i + 1:]

                    # Check if the generated word exists in wordList
                    # and has not already been visited
                    if new_word in words and new_word not in visited:

                        # Mark the word as visited
                        visited.add(new_word)

                        # Add the new word to the queue with incremented steps
                        queue.append((new_word, steps + 1))

        # Return 0 if no valid transformation sequence exists
        return 0
