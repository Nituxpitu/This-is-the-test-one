# 9 - Palindrome Number

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Math
**Problem Link:** https://leetcode.com/problems/palindrome-number/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** String Reversal Comparison
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** Converts the integer to a string, then compares each character with its mirrored counterpart using a counter to determine if all pairs match.

```python
class Solution(object):
    def isPalindrome(self,x):
        j=list(str(x))
        sum=0
        for i in range(len(str(x))):
            if j[i]==j[-i+-1]:
                sum=sum+1
            else:
                sum=sum-1
        if sum==len(j):
            return True
        else:
            return False
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Convert the number to a string to easily access digits by index.
2. Compare the first digit with the last, second with second-to-last, and so on.
3. Use a counter that increments on matches and decrements on mismatches.
4. If the counter equals the string length, every pair matched, so it is a palindrome.

---

## 3. Optimal Solution

- **Approach:** Reverse Half of Number
- **Time Complexity:** `O(log10(x))`
- **Space Complexity:** `O(1)`
- **Why it is better:** Avoids string conversion and extra space by reversing only the second half of the integer and comparing it with the first half.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def isPalindrome(self, x):
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        reverted = 0
        while x > reverted:
            reverted = reverted * 10 + x % 10
            x //= 10
        return x == reverted or x == reverted // 10
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Full String Reversal** | `O(n)` | `O(n)` | Convert to string and compare with its reversed version using slicing; simpler but uses extra space. |
| **Full Integer Reversal** | `O(log10(x))` | `O(1)` | Reverse the entire integer mathematically and compare with the original; handles overflow implicitly in Python. |

---

## 5. Key Revision Takeaways

- Negative numbers and numbers ending in zero (except zero itself) are never palindromes.
- Reversing half the number achieves O(1) space and is faster than string conversion.
- String-based solutions are acceptable for easy constraints but use extra memory.
