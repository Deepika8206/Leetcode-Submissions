# ======================================
# LeetCode Problem: search in rotated sorted array
# Language: python3
# Link: https://leetcode.com/problems/search-in-rotated-sorted-array/
# Synced by: LinkCode
# Date: 12/5/2026, 11:03:28 AM
# ======================================


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <=right:
            mid = (left + right)//2
            if nums[mid] == target:
                return mid 
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1 