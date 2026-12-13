# Problem: 238 - Product of Array Except Self
# Link: https://leetcode.com/problems/product-of-array-except-self/

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lst=[]
        pst=[]
        a=1
        pro=1
        for i in nums:
            pro=pro*i
        for j in nums:
            if j==0:
                pst=nums
                o=pst.index(j)
                pst.remove(j)
                for p in pst:
                    a=a*p
                lst.append(a)
                
                pst.insert(o,j)
            
            else:
                k=pro//j
                lst.append(k)
        return lst
        
        
