# Problem: 509 - Fibonacci Number
# Link: https://leetcode.com/problems/fibonacci-number/

class Solution:
    def fib(self, n: int) -> int:
        a=0
        b=1
        sum1=0
        for i in range(n):
            c=a
            a=b
            b=c+b
        return a
