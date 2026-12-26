# Problem: 3074 - Apple Redistribution into Boxes
# Link: https://leetcode.com/problems/apple-redistribution-into-boxes/

class Solution(object):
    def minimumBoxes(self, apple, capacity):
        su=0
        for i in apple:
            su=su+i
        capacity.sort()
        p=0
        d=len(capacity)
        rem=su
        for i in range(len(capacity)):
            rem=rem-capacity[-i-1]
            p=p+1
            if rem==0 or rem<0:
                break
        return p
