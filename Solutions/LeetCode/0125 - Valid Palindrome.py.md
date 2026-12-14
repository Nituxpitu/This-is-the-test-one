# 125 - Valid Palindrome

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** String, Two Pointers
**Problem Link:** https://leetcode.com/problems/valid-palindrome/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Filter and Reverse String
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code builds a new string containing only alphanumeric characters converted to lowercase, then checks if this string equals its reverse.

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        j=''
        
        for i in s:
            if i>='a' and i<='z' or i>='A' and i<='Z' or i>='0' and i<='9':
                if i.isupper():
                    j=j+i.lower()
                
                else:
                    j=j+i
                
                
        if j==j[::-1] or len(j)==0:
            return True
        else:
            return False
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. A palindrome reads the same forwards and backwards, so non-alphanumeric characters and case differences should be ignored.
2. First, iterate through the input string and keep only letters and digits.
3. Convert any uppercase letters to lowercase during this filtering step.
4. Compare the cleaned string with its reverse to determine if it is a palindrome.
5. Handle the edge case where the cleaned string is empty by returning true.

---

## 3. Optimal Solution

- **Approach:** Two Pointers In-Place
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Uses two pointers from both ends, skipping non-alphanumeric characters and comparing lowercase characters directly without allocating a new string, achieving O(1) extra space.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Regex Filtering** | `O(n)` | `O(n)` | Uses a regular expression to remove all non-alphanumeric characters, lowercases the result, and compares it to its reverse. |
| **Deque Character Comparison** | `O(n)` | `O(n)` | Pushes filtered lowercase characters into a deque, then repeatedly pops from both ends to compare, stopping early on mismatch. |

---

## 5. Key Revision Takeaways

- Two pointers can validate a palindrome in O(n) time and O(1) extra space by skipping invalid characters on the fly.
- Building a filtered string is simpler but uses O(n) extra memory; prefer in-place comparison when space matters.
