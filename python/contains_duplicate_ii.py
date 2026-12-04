# ======================================
# LeetCode Problem: contains duplicate ii
# Language: python3
# Link: https://leetcode.com/problems/contains-duplicate-ii/
# Synced by: LinkCode
# Date: 12/4/2026, 11:00:54 AM
# ======================================


class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {}
        for i , num in enumerate(nums):
            if num in seen and abs(i - seen[num]) <= k:
                return True
            seen[num] = i
        return False