# ======================================
# LeetCode Problem: find k closest elements
# Language: python3
# Link: https://leetcode.com/problems/find-k-closest-elements/
# Synced by: LinkCode
# Date: 12/5/2026, 9:54:57 AM
# ======================================


class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        left = 0
        right = len(arr) - k
        while left < right:
            mid = (left + right)//2
            if x - arr[mid] > arr[mid + k] - x:
                left +=1
            else:
                right -=1
        return arr[left:left+k]