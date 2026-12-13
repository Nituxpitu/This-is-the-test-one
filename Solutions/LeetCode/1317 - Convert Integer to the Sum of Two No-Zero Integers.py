# Problem: 1317 - Convert Integer to the Sum of Two No-Zero Integers
# Link: https://leetcode.com/problems/convert-integer-to-the-sum-of-two-no-zero-integers/

class Solution:
    def getNoZeroIntegers(self, n: int) -> List[int]:
        l=[]
        for i in range(1,n):
            for j in range(1,n):
                if i+j==n:
                    u=list(str(i))
                    p=list(str(j))
                    if "0" in p :
                        pass
                    elif "0" in u:
                        pass
                    else:   
                        l=[i,j]
                        return l
        
