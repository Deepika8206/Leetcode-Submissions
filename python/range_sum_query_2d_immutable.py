# ======================================
# LeetCode Problem: range sum query 2d immutable
# Language: python
# Link: https://leetcode.com/problems/range-sum-query-2d-immutable/
# Synced by: LinkCode
# Date: 12/2/2026, 9:52:08 AM
# ======================================


class NumMatrix(object):

    def __init__(self, matrix):
        """
        :type matrix: List[List[int]]
        """
        row = len(matrix)
        col = len(matrix[0])
        self.prefix =[[0] * (col+1) for _ in range(row +1)]
        for i in range(1,row +1):
            for j in range( 1, col+1):
                self.prefix[i][j] = (matrix[i-1][j-1] + self.prefix[i][j-1]+self.prefix[i-1][j] - self.prefix[i-1][j-1])

    def sumRegion(self, row1, col1, row2, col2):
        """
        :type row1: int
        :type col1: int
        :type row2: int
        :type col2: int
        :rtype: int
        """
        p = self.prefix 
        return (p[row2+1][col2 + 1] - p [row1][col2+1] - p[row2 +1][col1] + p[row1][col1])


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)