# ======================================
# LeetCode Problem: top k frequent elements
# Language: python
# Link: https://leetcode.com/problems/top-k-frequent-elements/
# Synced by: LinkCode
# Date: 11/29/2026, 8:12:35 PM
# ======================================


class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        count = {}
        for i in range(len(nums)):
            if nums[i] in count:
                count[nums[i]] +=1
            else:
                count[nums[i]] = 1
        sorted_count = sorted(count , key = count.get , reverse = True)
        return sorted_count[:k]