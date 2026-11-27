# ======================================
# LeetCode Problem: group anagrams
# Language: python
# Link: https://leetcode.com/problems/group-anagrams/
# Synced by: LinkCode
# Date: 11/27/2026, 9:59:52 PM
# ======================================


class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        seen = {}
        for s in strs:
            key = ''.join(sorted(s))
            if key in seen:
                seen[key].append(s)
            else:
                seen[key] = [s]
        return list(seen.values())