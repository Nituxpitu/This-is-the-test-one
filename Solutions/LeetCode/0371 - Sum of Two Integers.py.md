# 371 - Sum of Two Integers

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Bit Manipulation, Math
**Problem Link:** https://leetcode.com/problems/sum-of-two-integers/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Direct Addition
- **Time Complexity:** `O(1)`
- **Space Complexity:** `O(1)`
- **Summary:** The user simply assigns the inputs to local variables and returns their sum using Python's built-in addition operator.

```python
class Solution:
    def getSum(self, a: int, b: int) -> int:
        c=a
        d=b
        return c+d
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem asks for the sum of two integers.
2. Python supports direct addition of integers with the + operator.
3. Assigning inputs to local variables c and d does not change their values.
4. Returning c + d computes the required sum.
5. This approach passes because the platform does not enforce bit-manipulation constraints at runtime.

---

## 3. Optimal Solution

- **Approach:** Bitwise Addition with 32-bit Masking
- **Time Complexity:** `O(1)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Simulates integer addition using XOR for sum without carry and AND shifted left for carry, while masking to 32 bits to handle Python's arbitrary-precision integers and negative numbers correctly.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX = 0x7FFFFFFF
        while b != 0:
            a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
        return a if a <= MAX else ~(a ^ MASK)
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Built-in sum function** | `O(1)` | `O(1)` | Uses Python's sum() on a list containing the two integers; semantically identical to direct addition but slightly more overhead. |
| **Increment/Decrement Loop** | `O(\|b\|)` | `O(1)` | Repeatedly increments or decrements a by 1, \|b\| times; correct but far slower for large values and not suitable for production. |

---

## 5. Key Revision Takeaways

- LeetCode problem 371 expects bit manipulation, not the built-in + operator.
- Python's arbitrary-precision integers require explicit 32-bit masking to simulate fixed-width integer overflow.
- Direct addition is O(1) time and space but violates the problem's intended constraint.
