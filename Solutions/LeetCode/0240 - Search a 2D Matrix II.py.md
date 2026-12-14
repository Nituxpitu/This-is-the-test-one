# 240 - Search a 2D Matrix II

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search, Divide and Conquer, Matrix
**Problem Link:** https://leetcode.com/problems/search-a-2d-matrix-ii/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Brute Force
- **Time Complexity:** `O(m * n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates through every element of the matrix using nested loops and returns True as soon as the target is found.

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        p=len(matrix)
        k=len(matrix[0])
        for i in range(p):
            for j in range(k):
                if matrix[i][j]==target:
                    return True
        else:
            return False
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem asks to find if a target exists in a 2D matrix.
2. The simplest way to find an element is to check every single cell one by one.
3. I will use two nested loops to iterate over all rows and columns.
4. If the current element equals the target, I return True immediately.
5. If the loops finish without finding the target, I return False.

---

## 3. Optimal Solution

- **Approach:** Staircase Search
- **Time Complexity:** `O(m + n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** By starting from the top-right corner, we can eliminate a row or a column in each step: if the current value is greater than the target, move left; if smaller, move down. This is significantly faster than checking every cell.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        rows, cols = len(matrix), len(matrix[0])
        row, col = 0, cols - 1
        while row < rows and col >= 0:
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                col -= 1
            else:
                row += 1
        return False
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Binary Search per Row** | `O(m log n)` | `O(1)` | Perform a binary search on each row to find the target. This is faster than brute force but slower than the staircase approach. |
| **Divide and Conquer** | `O((mn)^log2(3))` | `O(log(mn))` | Recursively divide the matrix into quadrants and discard the quadrant that cannot contain the target based on the pivot value. |

---

## 5. Key Revision Takeaways

- Always leverage the sorted properties of a matrix to reduce search space.
- Brute force is a good starting point, but optimal solutions often use pointers to eliminate rows or columns.
