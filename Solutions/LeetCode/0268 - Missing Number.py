# Problem: 268 - Missing Number
# Link: https://leetcode.com/problems/missing-number/

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        p=len(nums)
        for i in range(0,p+1):
            if i not in nums:
                return i
            
        
