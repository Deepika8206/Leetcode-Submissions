# ======================================
# LeetCode Problem: product of array except self
# Language: python
# Link: https://leetcode.com/problems/product-of-array-except-self/
# Synced by: LinkCode
# Date: 11/29/2026, 8:56:41 PM
# ======================================


class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        result = [1] * n 
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix = prefix * nums[i]
        suffix = 1
        for i in range(n-1,-1,-1):
            result[i] = result[i] * suffix 
            suffix = suffix * nums[i]
        return result