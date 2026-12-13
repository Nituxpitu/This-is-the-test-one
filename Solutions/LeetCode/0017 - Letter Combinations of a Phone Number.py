# Problem: 17 - Letter Combinations of a Phone Number
# Link: https://leetcode.com/problems/letter-combinations-of-a-phone-number/

class Solution:
    from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        dic = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
        }
        
        if not digits:
            return []
        
        result = [""]  # start with an empty combination
        
        for d in digits:
            if d not in dic:
                continue  # ignore invalid digits
            temp = []
            for combination in result:
                for letter in dic[d]:
                    temp.append(combination + letter)
            result = temp  # update result with new combinations
        
        return result

            

