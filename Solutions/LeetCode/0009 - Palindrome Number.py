# Problem: 9 - Palindrome Number
# Link: https://leetcode.com/problems/palindrome-number/

class Solution(object):
    def isPalindrome(self,x):
        j=list(str(x))
        sum=0
        for i in range(len(str(x))):
            if j[i]==j[-i+-1]:
                sum=sum+1
            else:
                sum=sum-1
        if sum==len(j):
            return True
        else:
            return False



        
        
