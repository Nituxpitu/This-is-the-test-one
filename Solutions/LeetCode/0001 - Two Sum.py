# Problem: 1 - Two Sum
# Link: https://leetcode.com/problems/two-sum/

class Solution(object):
    def twoSum(self, nums, target):
        for j in range(0,len(nums)+1):
            for i in range(j+1,len(nums)):
                if nums[j]+nums[i]==target:
                    l=[j,i]
                    return l
            
        
        
        
        
        
        
        
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        
