# ======================================
# LeetCode Problem: sliding window maximum
# Language: python3
# Link: https://leetcode.com/problems/sliding-window-maximum/
# Synced by: LinkCode
# Date: 12/5/2026, 10:26:06 AM
# ======================================


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q = deque()
        result = []
        for i in range(len(nums)):
            if q and q[0] < i - k + 1:
                q.popleft()
            while q and nums[q[-1]] < nums[i]:
                q.pop()
            q.append(i)
            if i >= k - 1:
                result.append(nums[q[0]])
        return result
        