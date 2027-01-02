"""
LeetCode #1480 - Running Sum of 1d Array

Difficulty: Easy
Pattern: Running Sum / Prefix Sum
Topics: Array, Prefix Sum

Time Complexity: O(n)
Auxiliary Space Complexity: O(n)

Date Solved: 02/01/2027
Last Reinforced: N/A

Notes:
- Maintained a running sum using the previous cumulative result.
- Used the last element of the result array to calculate
  the next cumulative sum.
- Removed an unnecessary initial total variable.
- Both submissions were accepted.
- Independently solved without hints.

"""

class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        result = [nums[0]]

        for i in range(1, len(nums)):
            total = result[-1]
            result.append(total + nums[i])

        return result