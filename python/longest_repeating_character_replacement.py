# ======================================
# LeetCode Problem: longest repeating character replacement
# Language: python3
# Link: https://leetcode.com/problems/longest-repeating-character-replacement/
# Synced by: LinkCode
# Date: 12/4/2026, 12:09:36 PM
# ======================================


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        max_length= 0 
        max_freq = 0 
        count = {}
        for right in range(len(s)):
            count[s[right]] = count.get(s[right],0)+1
            max_freq = max(max_freq,count[s[right]])
            while (right - left + 1) - max_freq > k:
                count[s[left]] -=1
                left +=1
            max_length = max(max_length, right - left + 1)
        return max_length 