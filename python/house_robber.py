# ======================================
# LeetCode Problem: house robber
# Language: python
# Link: https://leetcode.com/problems/house-robber/
# Synced by: LinkCode
# Date: 12/3/2026, 10:02:57 AM
# ======================================


class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prev2 = 0
        prev1 = 0
        for money in nums:
            current = prev2 + money
            skip = prev1
            maxi = max(current,skip)
            prev2 = prev1
            prev1 = maxi
        return maxi