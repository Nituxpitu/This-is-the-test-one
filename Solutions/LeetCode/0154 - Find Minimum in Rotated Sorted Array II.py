# Problem: 154 - Find Minimum in Rotated Sorted Array II
# Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/

class Solution:
    def findMin(self, nums: List[int]) -> int:
        l=[]
        for i in nums:
            if i not in l:
                l.append(i)
        l.sort()
        return l[0]
