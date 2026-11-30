# ======================================
# LeetCode Problem: longest consecutive sequence
# Language: python
# Link: https://leetcode.com/problems/longest-consecutive-sequence/
# Synced by: LinkCode
# Date: 11/30/2026, 9:05:32 PM
# ======================================


class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        longest = 0
        num_set = set(nums)
        for num in num_set:
            if num - 1 not in num_set:
                length = 1
                current = num 
                while current + 1 in num_set:
                    length +=1
                    current+=1
                longest = max(longest,length)
        return longest