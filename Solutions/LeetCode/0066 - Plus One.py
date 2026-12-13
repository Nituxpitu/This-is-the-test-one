# Problem: 66 - Plus One
# Link: https://leetcode.com/problems/plus-one/

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        j=0
        i=0
        l=[]
        p=len(digits)
        c=p-1
        while(i<p):
            j=j+digits[i]*10**c
            i=i+1
            c=c-1

        j=j+1
        u=0
        t=list(str(j))
        m=[]
        for i in t:
            n=int(i)
            m.append(n)
        return m

        
