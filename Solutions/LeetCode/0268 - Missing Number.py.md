# 268 - Missing Number

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, Binary Search, Bit Manipulation, Hash Table, Math, Sorting
**Problem Link:** https://leetcode.com/problems/missing-number/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Sorting and Linear Search
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(1)`
- **Summary:** The code sorts the array and then iterates through all possible values from 0 to n, checking if each value exists in the array using a linear search.

```python
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        p=len(nums)
        for i in range(0,p+1):
            if i not in nums:
                return i
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The missing number must be one of the integers from 0 to n.
2. Sorting the array makes it easier to find gaps or missing values.
3. Iterate through every candidate number from 0 to n.
4. Check if the current candidate exists in the array using the 'in' operator.
5. Return the first candidate that is not found in the array.

---

## 3. Optimal Solution

- **Approach:** Mathematical Sum
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Calculating the expected sum of 0 to n and subtracting the actual sum of the array finds the missing number in linear time and constant space, avoiding sorting and repeated linear searches.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        actual_sum = sum(nums)
        return expected_sum - actual_sum
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **XOR Bit Manipulation** | `O(n)` | `O(1)` | XORing all indices and array elements cancels out present numbers, leaving the missing number as the result. |
| **Hash Set Lookup** | `O(n)` | `O(n)` | Store all array elements in a set for O(1) lookups, then iterate from 0 to n to find the missing number. |

---

## 5. Key Revision Takeaways

- Avoid using 'in' on a list inside a loop as it leads to O(n^2) time complexity.
- Mathematical formulas or bit manipulation often provide O(n) time and O(1) space solutions for missing number problems.
