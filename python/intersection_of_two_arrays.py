# ======================================
# LeetCode Problem: intersection of two arrays
# Language: python3
# Link: https://leetcode.com/problems/intersection-of-two-arrays/
# Synced by: LinkCode
# Date: 12/5/2026, 10:53:22 AM
# ======================================


class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        set1 = set(nums1)
        result = set()
        for num in nums2:
            if num in set1:
                result.add(num)
        return list(result)