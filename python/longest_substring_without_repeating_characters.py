# ======================================
# LeetCode Problem: longest substring without repeating characters
# Language: python3
# Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Synced by: LinkCode
# Date: 12/4/2026, 11:32:28 AM
# ======================================


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxlength = 0
        seen = set()
        left = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left +=1
            seen.add(s[right])
            length = right - left + 1
            maxlength = max(length , maxlength)
        return maxlength
