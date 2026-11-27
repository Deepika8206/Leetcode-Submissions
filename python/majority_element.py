# ======================================
# LeetCode Problem: majority element
# Language: python
# Link: https://leetcode.com/problems/majority-element/
# Synced by: LinkCode
# Date: 11/27/2026, 10:05:59 PM
# ======================================


class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        candidate = None
        count = 0 
        for num in nums:
            if count == 0:
                candidate = num
            if num == candidate:
                count +=1
            else:
                count -=1
        return candidate