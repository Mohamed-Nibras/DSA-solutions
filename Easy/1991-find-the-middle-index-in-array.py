"""
LeetCode 1991 - Find the Middle Index in Array

Difficulty: Easy

Pattern: 
- Running Sum / Prefix Sum

Topics (LeetCode): 
- Array
- Prefix Sum

Time Complexity: O(n)
Auxiliary Space Complexity: O(1)

Date Solved: 01/01/2027
Last Reinforced: N/A

Notes:
- Maintained left_sum and right_sum as running sums.
- Updated right_sum before comparison to exclude the current element.
- Updated left_sum after comparison to include the current element
  for the next iteration.
- Accepted on the first submission.
- Independently identified and corrected the update order.

"""

class Solution(object):
    def findMiddleIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left_sum = 0
        right_sum = sum(nums)

        for i in range(len(nums)):
            right_sum -= nums[i]

            if left_sum == right_sum:
                return i
            left_sum += nums[i]

        return -1