# Problem: 28 - Find the Index of the First Occurrence in a String
# Link: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

class Solution(object):
    def strStr(self, haystack, needle):
        d = ''
        m = len(needle)
        
        for i in range(len(haystack)):
            d += haystack[i]
            
            # Keep d at most length m by dropping the leftmost character
            if len(d) > m:
                d = d[1:]
                
            # Check for a match on every step once d reaches length m
            if d == needle:
                return i - m + 1
                
        return -1
