# Problem: 74 - Search a 2D Matrix
# Link: https://leetcode.com/problems/search-a-2d-matrix/

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        c=0
        for i in matrix :
            if target in i:
                c=c+1
            else:
                c=c+0
        if c==0:
            return False
        else:
            return True
        
