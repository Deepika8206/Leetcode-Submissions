# ======================================
# LeetCode Problem: 3sum
# Language: python3
# Link: https://leetcode.com/problems/3sum/
# Synced by: LinkCode
# Date: 12/5/2026, 11:41:54 AM
# ======================================


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        for i in range(len(nums) - 2):
            if i >0 and nums[i] == nums[i-1]:
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    result.append([nums[i],nums[left],nums[right]])
                    left +=1
                    right -=1
                    while left < right and nums[left] == nums[left - 1]:
                        left +=1
                    while left < right and nums[right] == nums[right + 1]:
                        right -=1
                elif total < 0:
                    left +=1
                else:
                    right -=1
        return result