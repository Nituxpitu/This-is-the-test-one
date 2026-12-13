# Problem: 35 - Search Insert Position
# Link: https://leetcode.com/problems/search-insert-position/

class Solution(object):
    def searchInsert(self, nums, target):
        for i in range(len(nums)):
            if nums[i]==target:
                return i
            elif target not in nums:
                nums.append(target)
                nums.sort()
                for i in range(len(nums)):
                    if nums[i]==target:
                        return i
                
            
                
                
            
