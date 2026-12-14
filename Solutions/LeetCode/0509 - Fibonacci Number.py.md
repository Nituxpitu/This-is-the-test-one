# 509 - Fibonacci Number

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Dynamic Programming, Math, Memoization, Recursion
**Problem Link:** https://leetcode.com/problems/fibonacci-number/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Iterative Fibonacci
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates n times, updating two variables to track consecutive Fibonacci numbers, then returns the nth value.

```python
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
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The Fibonacci sequence starts with F(0)=0 and F(1)=1, and each subsequent number is the sum of the previous two.
2. To compute F(n) without recursion, keep two variables representing the last two Fibonacci numbers.
3. Iterate n times, shifting the variables forward so that after the loop one variable holds F(n).
4. Return that variable as the answer.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Recursive Fibonacci
- **Time Complexity:** `O(2^n)`
- **Space Complexity:** `O(n)`
- **How it works:** A direct recursive implementation follows the mathematical definition but recomputes subproblems exponentially, making it much slower than the iterative approach.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        return self.fib(n - 1) + self.fib(n - 2)
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Memoized Recursion** | `O(n)` | `O(n)` | Caches results of recursive calls to avoid redundant work, trading extra memory for linear time. |
| **Matrix Exponentiation** | `O(log n)` | `O(log n)` | Uses fast exponentiation of the Fibonacci Q-matrix to compute F(n) in logarithmic time. |
| **Binet's Formula** | `O(1)` | `O(1)` | Computes F(n) directly using the closed-form expression involving the golden ratio, but may suffer from floating-point precision issues for large n. |

---

## 5. Key Revision Takeaways

- Iterative DP with two variables gives O(n) time and O(1) space for Fibonacci.
- Avoid naive recursion for Fibonacci because it causes exponential recomputation.
