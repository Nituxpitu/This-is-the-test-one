# 7 - Reverse Integer

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Math
**Problem Link:** https://leetcode.com/problems/reverse-integer/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** String Reversal with List
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code converts the integer to a list of characters, removes the negative sign if present, reverses the digits using a while loop, reconstructs the string, converts back to int, and checks the 32-bit signed integer range.

```python
class Solution:
    def reverse(self, x: int) -> int:
        j=""
        p=list(str(x))
        if '-' in p:
            k=len(p)
            p.remove('-')
            i=0
            o=k-1
            while (o>i):
                j=j+p[o-i-1]
                i=i+1
            j='-'+j
            m=int(j)
            if  m in range(-2**31,2**31 -1):
                return m
            else:
                return 0
        else:
            i=0
            k=len(p)
            o=k
            while (o>i):
                j=j+p[o-i-1]
                i=i+1
            
            m=int(j)
            if  m in range(-2**31,2**31 -1):
                return m
            else:
                return 0
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Convert the integer to a string and then to a list of characters to manipulate digits individually.
2. Check if the number is negative by looking for '-' in the list.
3. If negative, remove the sign, reverse the remaining digits using index arithmetic, then prepend '-' back.
4. If positive, reverse all digits using the same index arithmetic.
5. Convert the reversed string back to an integer.
6. Check if the result fits within the 32-bit signed integer range [-2^31, 2^31 - 1], returning 0 if it overflows.

---

## 3. Optimal Solution

- **Approach:** Mathematical Digit Extraction
- **Time Complexity:** `O(log10(x))`
- **Space Complexity:** `O(1)`
- **Why it is better:** This approach avoids string conversion and list allocation entirely. It extracts digits using modulo and division, builds the reversed number arithmetically, and checks overflow bounds before each multiplication, making it more efficient in both time and space.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31
        rev = 0
        while x != 0:
            pop = x % 10 if x > 0 else x % -10
            x = x // 10 if x > 0 else -(-x // 10)
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and pop > 7):
                return 0
            if rev < INT_MIN // 10 or (rev == INT_MIN // 10 and pop < -8):
                return 0
            rev = rev * 10 + pop
        return rev
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **String Slicing** | `O(n)` | `O(n)` | Uses Python string slicing to reverse digits directly, which is concise but still allocates O(n) space for the string. |
| **Deque Digit Reversal** | `O(n)` | `O(n)` | Uses a deque to pop digits from both ends, which is slower due to overhead and unnecessary for simple reversal. |

---

## 5. Key Revision Takeaways

- Mathematical digit extraction avoids string conversion overhead and uses O(1) extra space.
- Always check 32-bit integer overflow bounds before multiplying to prevent overflow in languages with fixed-size integers.
- Python's arbitrary precision integers make overflow checks explicit but necessary for LeetCode constraints.
