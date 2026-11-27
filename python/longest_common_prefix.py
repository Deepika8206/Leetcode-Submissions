# ======================================
# LeetCode Problem: longest common prefix
# Language: python
# Link: https://leetcode.com/problems/longest-common-prefix/
# Synced by: LinkCode
# Date: 11/27/2026, 9:56:56 PM
# ======================================


class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        prefix = strs[0]
        for s in strs[1:]:
            while not s.startswith(prefix):
                prefix = prefix[:-1]
            if prefix == "":
                return ""
        return prefix
            
