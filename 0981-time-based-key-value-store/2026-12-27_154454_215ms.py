# 981. Time Based Key-Value Store  [Medium]
# Topics: Hash Table, String, Binary Search, Design
# Runtime: 215 ms (beats 32.97%) | Memory: 68.8 MB (beats 79.39%)
# Submitted: 2026-12-27 15:44
# https://leetcode.com/problems/time-based-key-value-store/

class TimeMap:

    # Approach: Use a hash map to store each key along with a list of 
    # (value, timestamp) pairs.
    # Since timestamps are strictly increasing for each key, the values
    # are automatically stored in sorted order by timestamp.
    # For get(), use binary search to find the rightmost timestamp that 
    # is less than or equal to the given timestamp.
    # If no valid timestamp exists, return an empty string.
    # TC: O(1) amortized for set(), O(log n) for get()
    # SC: O(n) overall, where n is the total number of set() operations.

    def __init__(self):

        # (key, [val, timestamp])
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:

        # TC: O(1), SC: O(1)

        # initialize an empty list for a new key
        if key not in self.store:
            self.store[key] = []

        # append the value and timestamp to the key's list
        self.store[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:

        # TC: O(log n), SC: O(1)

        res = ''

        # get the list of values associated with the key
        values = self.store.get(key, [])

        lo, hi = 0, len(values) - 1

        # perform binary search to find the rightmost valid timestamp
        while lo <= hi:

            mid = (lo + hi) // 2

            # check if the current timestamp is less than or equal to the target
            if values[mid][1] <= timestamp:

                # update the result with the current valid value
                res = values[mid][0]

                # search the right half for a potentially more recent timestamp
                lo = mid + 1

            else:
                # search the left half since the current timestamp is too large
                hi = mid - 1

        # return the most recent valid value, or an empty string if none exists
        return res


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)
