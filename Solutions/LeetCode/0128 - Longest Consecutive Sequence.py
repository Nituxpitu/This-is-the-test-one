# Problem: 128 - Longest Consecutive Sequence
# Link: https://leetcode.com/problems/longest-consecutive-sequence/

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums.sort()
        tums=[]
        tums = sorted(set(nums))
        funs=[]
        a=1
        for i in range(len(tums)-1):
            
            if tums[i+1]==tums[i]+1 :
                a=a+1
            else:
                funs.append(a)
                a=1
        funs.append(a)
        return max(funs)
