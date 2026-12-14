# 66 - Plus One

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, Math
**Problem Link:** https://leetcode.com/problems/plus-one/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Convert to Integer
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code converts the digit array into a single integer by summing digits multiplied by powers of 10, adds one to that integer, converts the result back to a string, and then maps each character back to an integer in a list.

```python
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        j=0
        i=0
        l=[]
        p=len(digits)
        c=p-1
        while(i<p):
            j=j+digits[i]*10**c
            i=i+1
            c=c-1

        j=j+1
        u=0
        t=list(str(j))
        m=[]
        for i in t:
            n=int(i)
            m.append(n)
        return m
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem requires adding one to a number represented as an array of digits.
2. The simplest way to add one is to treat the array as a whole number, increment it, and convert it back.
3. Iterate through the array from left to right, multiplying each digit by the appropriate power of 10 based on its position from the right.
4. Sum these values to get the integer representation of the digits.
5. Add one to the resulting integer.
6. Convert the incremented integer to a string, then iterate through the string to convert each character back into an integer and store it in a list.

---

## 3. Optimal Solution

- **Approach:** In-Place Carry Propagation
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** This approach iterates from the least significant digit to the most significant digit, handling the carry directly. It avoids converting the entire array to a large integer, which can be inefficient or cause overflow in languages with fixed-size integers, and modifies the array in place to save space.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        for i in range(n - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Recursive Carry** | `O(n)` | `O(n)` | Uses recursion to traverse to the end of the array and propagate the carry back up the call stack. It is conceptually clean but uses extra stack space. |
| **String Manipulation** | `O(n)` | `O(n)` | Joins the digits into a string, converts to an integer, adds one, and splits back into a list. Similar to the user's approach but more concise in Python. |

---

## 5. Key Revision Takeaways

- Avoid converting large digit arrays to integers in languages with fixed integer limits to prevent overflow.
- Iterating from the end of the array allows for efficient in-place carry handling.
- Remember to handle the edge case where all digits are 9, requiring a new leading digit.
