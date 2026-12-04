# ======================================
# LeetCode Problem: minimum size subarray sum
# Language: python3
# Link: https://leetcode.com/problems/minimum-size-subarray-sum/
# Synced by: LinkCode
# Date: 12/4/2026, 12:49:08 PM
# ======================================


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        total = 0
        min_len = float('inf')
        for right in range(len(nums)):
            total += nums[right]
            while total >= target:
                min_len = min(min_len , right - left + 1)
                total -= nums[left]
                left +=1
        return 0 if min_len == float('inf') else min_len