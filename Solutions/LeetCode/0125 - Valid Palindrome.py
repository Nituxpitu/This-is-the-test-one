# Problem: 125 - Valid Palindrome
# Link: https://leetcode.com/problems/valid-palindrome/

class Solution:
    def isPalindrome(self, s: str) -> bool:
        j=''
        
        for i in s:
            if i>='a' and i<='z' or i>='A' and i<='Z' or i>='0' and i<='9':
                if i.isupper():
                    j=j+i.lower()
                
                else:
                    j=j+i
                
                
        if j==j[::-1] or len(j)==0:
            return True
        else:
            return False
