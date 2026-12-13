# Problem: 162 - Find Peak Element
# Link: https://leetcode.com/problems/find-peak-element/

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        j=max(nums)
        return nums.index(j)
        
