# ======================================
# LeetCode Problem: valid parentheses
# Language: python3
# Link: https://leetcode.com/problems/valid-parentheses/
# Synced by: LinkCode
# Date: 12/5/2026, 10:35:58 AM
# ======================================


class Solution:
    def isValid(self, s: str) -> bool:
        pairs = { ')': '(' , '}':'{',']':'['}
        stack = []
        for ch in s:
            if ch in '{[(':
                stack.append(ch)
            else:
                if not stack or stack.pop() != pairs[ch]:
                    return False
        return len(stack) == 0