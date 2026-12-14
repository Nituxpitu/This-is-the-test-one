# Problem: 27 - Remove Element
# Link: https://leetcode.com/problems/remove-element/

class Solution(object):
    def removeElement(self, nums, val) :
        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        
        return k
