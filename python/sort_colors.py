# ======================================
# LeetCode Problem: sort colors
# Language: python
# Link: https://leetcode.com/problems/sort-colors/
# Synced by: LinkCode
# Date: 11/27/2026, 10:17:23 PM
# ======================================


class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i] <= nums[j]:
                    nums[i],nums[j]=nums[j],nums[i]
        return nums