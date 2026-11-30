# ======================================
# LeetCode Problem: majority element ii
# Language: python
# Link: https://leetcode.com/problems/majority-element-ii/
# Synced by: LinkCode
# Date: 11/30/2026, 9:22:02 PM
# ======================================


class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        candidate1 = candidate2 = None
        count1 = count2 =0
        for num in nums:
            if num == candidate1:
                count1 +=1
            elif num == candidate2:
                count2 +=1
            elif count1 == 0:
                candidate1 = num
                count1 = 1
            elif count2 == 0:
                candidate2 = num
                count2 = 1
            else:
                count1 -=1
                count2 -= 1
        result = []
        for c in (candidate1,candidate2):
            if c is not None and nums.count(c) > len(nums) // 3:
                if c not in result:
                    result.append(c)
        return result