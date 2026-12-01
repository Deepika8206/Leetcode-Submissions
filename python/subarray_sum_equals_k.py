# ======================================
# LeetCode Problem: subarray sum equals k
# Language: python
# Link: https://leetcode.com/problems/subarray-sum-equals-k/
# Synced by: LinkCode
# Date: 12/1/2026, 12:16:31 PM
# ======================================


class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        prefix = 0
        result = 0
        count = {0:1}
        for num in nums:
            prefix += num
            if prefix - k in count:
                result += count[prefix - k]
            count[prefix] = count.get(prefix, 0)+1
        return result