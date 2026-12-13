# Problem: 153 - Find Minimum in Rotated Sorted Array
# Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

class Solution:
    def findMin(self, nums: List[int]) -> int:
        num=nums[0]
        for i in nums:
            if i<num:
                num=i
            else:
                continue
        return num
