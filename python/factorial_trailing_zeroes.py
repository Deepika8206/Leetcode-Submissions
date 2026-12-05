# ======================================
# LeetCode Problem: factorial trailing zeroes
# Language: python3
# Link: https://leetcode.com/problems/factorial-trailing-zeroes/
# Synced by: LinkCode
# Date: 12/5/2026, 2:23:38 PM
# ======================================


class Solution:
    def trailingZeroes(self, n: int) -> int:
        count = 0
        while n > 0:
            n = n // 5
            count = count + n
        return count