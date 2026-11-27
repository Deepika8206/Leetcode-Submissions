# ======================================
# LeetCode Problem: valid anagram
# Language: python
# Link: https://leetcode.com/problems/valid-anagram/
# Synced by: LinkCode
# Date: 11/27/2026, 9:50:07 PM
# ======================================


class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        seen = {}
        if len(s) != len(t):
            return False
        for st in s:
            seen[st] = seen.get(st,0)+1
        for stt in t:
            if seen.get(stt,0) == 0:
                return False
            seen[stt] -=1
        return True 