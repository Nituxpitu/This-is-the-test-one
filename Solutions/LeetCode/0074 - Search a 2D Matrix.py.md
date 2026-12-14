# 74 - Search a 2D Matrix

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search, Matrix
**Problem Link:** https://leetcode.com/problems/search-a-2d-matrix/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Linear Scan with Membership Check
- **Time Complexity:** `O(m * n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates through each row of the matrix and uses Python's `in` operator to check if the target exists in that row. It counts occurrences and returns True if the count is greater than zero.

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        c=0
        for i in matrix :
            if target in i:
                c=c+1
            else:
                c=c+0
        if c==0:
            return False
        else:
            return True
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem asks to find a target value in a 2D matrix.
2. A straightforward way to solve this is to check every element in the matrix one by one.
3. The user decided to iterate through each row and use the `in` keyword to see if the target is present in that row.
4. They used a counter `c` to track if the target was found in any row.
5. Finally, they return True if the counter is non-zero, otherwise False.

---

## 3. Optimal Solution

- **Approach:** Binary Search on Flattened Matrix
- **Time Complexity:** `O(log(m * n))`
- **Space Complexity:** `O(1)`
- **Why it is better:** Since the matrix is sorted row-wise and column-wise, it can be treated as a single sorted 1D array. Binary search is performed on this virtual array by mapping the 1D index to 2D coordinates using division and modulo operations, which is significantly faster than scanning every element.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        rows, cols = len(matrix), len(matrix[0])
        left, right = 0, rows * cols - 1
        while left <= right:
            mid = (left + right) // 2
            mid_val = matrix[mid // cols][mid % cols]
            if mid_val == target:
                return True
            elif mid_val < target:
                left = mid + 1
            else:
                right = mid - 1
        return False
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Staircase Search** | `O(m + n)` | `O(1)` | Start from the top-right corner and move left if the current value is greater than the target, or down if it is smaller. This efficiently narrows down the search space without checking every element. |
| **Row Binary Search** | `O(m * log n)` | `O(1)` | First identify which row the target could belong to by comparing it with the first and last elements of each row, then perform a binary search within that specific row. |

---

## 5. Key Revision Takeaways

- Always look for sorted properties in the input to apply binary search for logarithmic time complexity.
- Avoid using `in` on lists inside loops in performance-critical code, as it results in O(n) complexity per check.
