# ======================================
# LeetCode Problem: contains duplicate
# Language: python
# Link: https://leetcode.com/problems/contains-duplicate/
# Synced by: LinkCode
# Date: 11/27/2026, 9:45:31 PM
# ======================================


class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False