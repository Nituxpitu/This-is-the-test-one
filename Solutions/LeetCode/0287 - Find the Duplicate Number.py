# Problem: 287 - Find the Duplicate Number
# Link: https://leetcode.com/problems/find-the-duplicate-number/

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums.sort()
        n=len(nums)
        for i in range(n):
            if nums[i]==nums[i+1]:
                return nums[i]
            
        
