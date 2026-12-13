# Problem: 20 - Valid Parentheses
# Link: https://leetcode.com/problems/valid-parentheses/

class Solution:
    def isValid(self, s: str) -> bool:
        dic={')':'(',']':'[','}':'{'}
        p=['{','(','[']
        m=0
        j=len(s)
        l=[]
        i=0
        for i in s:
            if i in dic:
                if l and l[-1]==dic[i]:
                    l.pop()
                else:
                    return False
            else:
                l.append(i)
        if len(l)==0:
            return True
        else:
            return False
