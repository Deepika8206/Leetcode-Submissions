# ======================================
# LeetCode Problem: binary search
# Language: python3
# Link: https://leetcode.com/problems/binary-search/
# Synced by: LinkCode
# Date: 12/5/2026, 10:56:21 AM
# ======================================


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <=right:
            mid = (left+right) //2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1 
        return -1