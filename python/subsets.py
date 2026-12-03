# ======================================
# LeetCode Problem: subsets
# Language: python3
# Link: https://leetcode.com/problems/subsets/
# Synced by: LinkCode
# Date: 12/3/2026, 11:44:48 AM
# ======================================


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        current = []
        def backtrack(index):
            if index == len(nums):
                result.append(current.copy())
                return
            current.append(nums[index])
            backtrack(index +1)
            current.pop()
            backtrack(index + 1)
        backtrack(0)
        return result