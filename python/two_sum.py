# ======================================
# LeetCode Problem: two sum
# Language: python
# Link: https://leetcode.com/problems/two-sum/
# Synced by: LinkCode
# Date: 11/27/2026, 9:53:14 PM
# ======================================


class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}
        for i in range (len(nums)):
            needed = target - nums[i]
            if needed in seen:
                return [seen[needed],i]
            seen[nums[i]] = i