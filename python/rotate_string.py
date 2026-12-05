# ======================================
# LeetCode Problem: rotate string
# Language: python3
# Link: https://leetcode.com/problems/rotate-string/
# Synced by: LinkCode
# Date: 12/5/2026, 11:54:26 AM
# ======================================


class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
        return goal in (s+s)
