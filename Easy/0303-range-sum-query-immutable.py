"""
LeetCode #303 - Range Sum Query - Immutable

Difficulty: Easy
Pattern: Prefix Sum
Topics: Array, Design, Prefix Sum

Time Complexity:
- Initialization: O(n)
- sumRange(): O(1)

Auxiliary Space Complexity: O(n)

Date Solved: 19/11/2026
Last Reinforced: N/A

Notes:
- Used an exclusive prefix sum array where prefix[i]
  stores the sum of elements before index i.
- Calculated range sums in O(1) using prefix sums.
- Handles left == 0 separately to avoid negative indexing.
- Initial direct summation approach was replaced with
  prefix sums for efficient repeated queries.

"""

class NumArray(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.nums = nums
        self.prefix = []
        current = 0

        for i in range(len(nums)):
            self.prefix.append(current)
            current += self.nums[i]

    def sumRange(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """

        if left == 0:
            return self.prefix[right] + self.nums[right]

        return self.prefix[right] - self.prefix[left] + self.nums[right]