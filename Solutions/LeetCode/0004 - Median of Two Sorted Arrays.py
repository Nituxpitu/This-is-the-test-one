# Problem: 4 - Median of Two Sorted Arrays
# Link: https://leetcode.com/problems/median-of-two-sorted-arrays/

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        j=nums1+nums2
        p=len(j)
        for i in range(p):
            for k in range(p):
                if j[i]>j[k]:
                    temp=j[i]
                    j[i]=j[k]
                    j[k]=temp
        if p%2==0:
            l=p//2
            median=(j[l-1]+j[l])/2
            return median
        else:
            l=(p//2)+1
            median=j[l-1]
            return median
        
