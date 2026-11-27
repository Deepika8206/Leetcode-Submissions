# ======================================
# LeetCode Problem: remove element
# Language: python
# Link: https://leetcode.com/problems/remove-element/
# Synced by: LinkCode
# Date: 11/27/2026, 10:02:33 PM
# ======================================


class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k +=1
        return k 
        