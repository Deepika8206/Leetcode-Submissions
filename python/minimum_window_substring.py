# ======================================
# LeetCode Problem: minimum window substring
# Language: python3
# Link: https://leetcode.com/problems/minimum-window-substring/
# Synced by: LinkCode
# Date: 12/4/2026, 10:40:23 AM
# ======================================


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""
        need = {}
        for ch in t:
            need[ch] = need.get(ch,0) + 1
        required = len(need)
        left = 0
        min_len = float('inf')
        have = 0
        window = {}
        result =""
        for right in range(len(s)):
            ch = s[right]
            window[ch] = window.get(ch,0) + 1
            if ch in need and window[ch] == need[ch]:
                have +=1
            while have == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    result = s[left:right+1]
                left_ch = s[left]
                window[left_ch] -=1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    have -=1
                left +=1
        return result 
                    