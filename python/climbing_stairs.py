# ======================================
# LeetCode Problem: climbing stairs
# Language: python
# Link: https://leetcode.com/problems/climbing-stairs/
# Synced by: LinkCode
# Date: 12/3/2026, 9:57:10 AM
# ======================================


class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 1:
            return n
        prev1 =1
        prev2 = 1
        for i in range(2,n+1):
            current = prev1 + prev2
            prev2 = prev1
            prev1 = current
        return prev1