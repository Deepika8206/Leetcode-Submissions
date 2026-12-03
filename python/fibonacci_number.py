# ======================================
# LeetCode Problem: fibonacci number
# Language: python
# Link: https://leetcode.com/problems/fibonacci-number/
# Synced by: LinkCode
# Date: 12/3/2026, 9:51:02 AM
# ======================================


class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 1:
            return n
        dp= [0] * (n+1)
        dp[0] = 0
        dp[1] = 1
        for i in range(2,n+1):
            dp[i] = dp[i-1] +dp[i-2]
        return dp[n]
