# Problem: 7 - Reverse Integer
# Link: https://leetcode.com/problems/reverse-integer/

class Solution:
    def reverse(self, x: int) -> int:
        j=""
        p=list(str(x))
        if '-' in p:
            k=len(p)
            p.remove('-')
            i=0
            o=k-1
            while (o>i):
                j=j+p[o-i-1]
                i=i+1
            j='-'+j
            m=int(j)
            if  m in range(-2**31,2**31 -1):
                return m
            else:
                return 0
        else:
            i=0
            k=len(p)
            o=k
            while (o>i):
                j=j+p[o-i-1]
                i=i+1
            
            m=int(j)
            if  m in range(-2**31,2**31 -1):
                return m
            else:
                return 0
                

        
            

        
