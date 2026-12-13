# Problem: 150 - Evaluate Reverse Polish Notation
# Link: https://leetcode.com/problems/evaluate-reverse-polish-notation/

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
    
        lst=[]
        mst=["+","-","/","*"]
        for i in tokens:
            if i not in mst:
                lst.append(int(i))
            elif i=="+":
                x=len(lst)
                ans=lst[x-2]+lst[x-1]
                lst.pop()
                lst.pop()
                lst.append(ans)
            elif i=="-":
                x=len(lst)
                ans=lst[x-2]-lst[x-1]
                
                lst.pop()
                lst.pop()
                lst.append(ans)
            elif i=="*":
                x=len(lst)
                ans=lst[x-2]*lst[x-1]
                lst.pop()
                lst.pop()
                lst.append(ans)
            else:
                x=len(lst)
                ans=int(lst[x-2]/lst[x-1])
                lst.pop()
                lst.pop()
                lst.append(ans)
        return lst[0]
        
        
