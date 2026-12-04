# ======================================
# LeetCode Problem: best time to buy and sell stock
# Language: python3
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Synced by: LinkCode
# Date: 12/4/2026, 10:45:20 AM
# ======================================


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minprice = prices[0]
        maxprofit = 0
        for price in prices:
            minprice = min(price,minprice)
            profit = price - minprice
            maxprofit = max(profit , maxprofit)
        return maxprofit