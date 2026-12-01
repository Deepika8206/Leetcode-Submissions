# ======================================
# LeetCode Problem: first missing positive
# Language: python
# Link: https://leetcode.com/problems/first-missing-positive/
# Synced by: LinkCode
# Date: 12/1/2026, 12:47:01 PM
# ======================================


class Solution(object):
    def firstMissingPositive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        i = 0
        while i < n:
            current_index = nums[i] - 1
            if 1 <= nums[i] <= n and nums[i] != nums[current_index]:
                nums[i] , nums[current_index] = nums[current_index],nums[i]
            else:
                i +=1
        for i in range(n): 
            if nums[i] != i + 1:
                return i + 1
        return n + 1