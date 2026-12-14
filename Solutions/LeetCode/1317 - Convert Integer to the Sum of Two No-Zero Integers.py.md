# 1317 - Convert Integer to the Sum of Two No-Zero Integers

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Math
**Problem Link:** https://leetcode.com/problems/convert-integer-to-the-sum-of-two-no-zero-integers/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Brute Force Nested Loop
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates over all pairs (i, j) from 1 to n-1, checks if i + j equals n, and verifies that neither number contains the digit '0' before returning the pair.

```python
class Solution:
    def getNoZeroIntegers(self, n: int) -> List[int]:
        l=[]
        for i in range(1,n):
            for j in range(1,n):
                if i+j==n:
                    u=list(str(i))
                    p=list(str(j))
                    if "0" in p :
                        pass
                    elif "0" in u:
                        pass
                    else:   
                        l=[i,j]
                        return l
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem requires finding two positive integers that sum to n and neither contains the digit zero.
2. A straightforward way is to try every possible first integer i from 1 to n-1.
3. For each i, try every possible second integer j from 1 to n-1.
4. Check if i + j equals n.
5. Convert both numbers to strings and ensure neither contains the character '0'.
6. Return the first valid pair found.

---

## 3. Optimal Solution

- **Approach:** Single Loop with Complement
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Instead of checking all pairs, iterate i from 1 to n-1 and compute j = n - i directly. This reduces the search space from O(n^2) to O(n) while still checking the no-zero condition for both numbers.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def getNoZeroIntegers(self, n: int) -> List[int]:
        for i in range(1, n):
            j = n - i
            if '0' not in str(i) and '0' not in str(j):
                return [i, j]
        return []
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Greedy Digit Construction** | `O(log n)` | `O(log n)` | Construct the two numbers digit by digit from most significant to least, splitting each digit of n into non-zero parts while handling carries, which avoids scanning all candidates. |
| **Brute Force with Early Break** | `O(n^2)` | `O(1)` | Similar to the user's approach but breaks the inner loop as soon as i + j exceeds n, reducing unnecessary iterations while remaining a nested loop. |

---

## 5. Key Revision Takeaways

- When one variable is determined by the other (j = n - i), replace a nested loop with a single loop to improve time complexity.
- Checking for forbidden digits via string conversion is simple and sufficient for easy constraints.
