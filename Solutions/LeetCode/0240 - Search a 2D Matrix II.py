# Problem: 240 - Search a 2D Matrix II
# Link: https://leetcode.com/problems/search-a-2d-matrix-ii/

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        p=len(matrix)
        k=len(matrix[0])
        for i in range(p):
            for j in range(k):
                if matrix[i][j]==target:
                    return True
        else:
            return False
