# ======================================
# LeetCode Problem: reverse words in a string
# Language: python3
# Link: https://leetcode.com/problems/reverse-words-in-a-string/
# Synced by: LinkCode
# Date: 12/5/2026, 1:13:55 PM
# ======================================


class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        result = ""
        for i in range(len(words) -1 , -1 , -1):
            result = result + words[i]
            if i != 0 :
                result = result + " "
        return result