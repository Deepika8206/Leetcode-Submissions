# ======================================
# LeetCode Problem: sort an array
# Language: python
# Link: https://leetcode.com/problems/sort-an-array/
# Synced by: LinkCode
# Date: 12/1/2026, 10:04:11 PM
# ======================================


class Solution(object):
    def sortArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        if len(nums) <= 1:
            return nums
        mid = len(nums) // 2
        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])
        return self.mergeArray(left,right)
    def mergeArray(self,left,right):
        result = []
        i = 0
        j=0
        while i < len(left) and j <len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i +=1
            else:
                result.append(right[j])
                j +=1
        while i < len(left):
            result.append(left[i])
            i +=1
        while j <len(right):
            result.append(right[j])
            j +=1
        return result 