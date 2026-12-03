# ======================================
# LeetCode Problem: longest increasing subsequence
# Language: python
# Link: https://leetcode.com/problems/longest-increasing-subsequence/
# Synced by: LinkCode
# Date: 12/3/2026, 11:31:03 AM
# ======================================


class Solution(object):
    def lengthOfLIS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        dp = [1] * n 
        for i in range(n):
            for j in range(i):
                if nums[j] <nums[i]:
                    dp[i] = max(dp[i],dp[j]+1)
        return max(dp)