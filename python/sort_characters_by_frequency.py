# ======================================
# LeetCode Problem: sort characters by frequency
# Language: python3
# Link: https://leetcode.com/problems/sort-characters-by-frequency/
# Synced by: LinkCode
# Date: 12/5/2026, 11:50:20 AM
# ======================================


class Solution:
    def frequencySort(self, s: str) -> str:
        frequency = {}
        for ch in s:
            frequency[ch] = frequency.get(ch,0) + 1
        chars = sorted(frequency , key = lambda ch : frequency[ch] , reverse = True)
        result = ""
        for ch in chars:
            result = result + ch * frequency[ch]
        return result     