# 17 - Letter Combinations of a Phone Number

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Backtracking, Hash Table, String
**Problem Link:** https://leetcode.com/problems/letter-combinations-of-a-phone-number/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Iterative Combination Building
- **Time Complexity:** `O(3^N * 4^M)`
- **Space Complexity:** `O(3^N * 4^M)`
- **Summary:** The code iteratively builds combinations by starting with an empty string and appending each possible letter for every digit in the input string.

```python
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
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Observe that each digit maps to a set of letters, and we need all possible combinations of these letters.
2. Start with a base result containing an empty string to seed the combination process.
3. For each digit in the input, iterate through existing combinations and append every possible letter for that digit.
4. Update the result list with these new combinations for the next digit.
5. Return the final list of combinations, handling the empty input case separately.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Recursive Backtracking
- **Time Complexity:** `O(3^N * 4^M)`
- **Space Complexity:** `O(3^N * 4^M)`
- **How it works:** This approach uses recursion to explore all possible letter combinations by building strings one character at a time and backtracking after each recursive call.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        
        phone = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }
        
        def backtrack(index, path):
            if len(path) == len(digits):
                combinations.append(''.join(path))
                return
            
            possible_letters = phone[digits[index]]
            for letter in possible_letters:
                path.append(letter)
                backtrack(index + 1, path)
                path.pop()
        
        combinations = []
        backtrack(0, [])
        return combinations
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Cartesian Product** | `O(3^N * 4^M)` | `O(3^N * 4^M)` | Uses itertools.product to compute the Cartesian product of letter groups for each digit, then joins the tuples into strings. |

---

## 5. Key Revision Takeaways

- Iterative building avoids recursion overhead and is intuitive for combination problems.
- Always handle empty input edge cases explicitly in combinatorial problems.
