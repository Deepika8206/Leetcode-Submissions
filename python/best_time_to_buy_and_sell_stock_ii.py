# ======================================
# LeetCode Problem: best time to buy and sell stock ii
# Language: python
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
# Synced by: LinkCode
# Date: 11/30/2026, 9:09:40 PM
# ======================================


class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        maxprofit = 0
        for i in range(1,len(prices)):
            if prices[i] > prices[i-1]:
                maxprofit += prices[i] - prices[i-1]
        return maxprofit