# 167 - Two Sum II - Input Array Is Sorted

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search, Two Pointers
**Problem Link:** https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Two Pointers
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** Uses two pointers at the start and end of the sorted array, moving them inward based on whether the current sum is less than or greater than the target.

```python
from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) - 1
        while i < j:
            s = numbers[i] + numbers[j]
            if s == target:
                return [i + 1, j + 1]
            if s < target:
                i += 1
            else:
                j -= 1
        return []
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The array is sorted, so the sum of the smallest and largest elements gives a baseline for comparison.
2. If the sum equals the target, return the 1-based indices.
3. If the sum is less than the target, move the left pointer right to increase the sum.
4. If the sum is greater than the target, move the right pointer left to decrease the sum.
5. Repeat until the pointers meet or the target is found.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Binary Search
- **Time Complexity:** `O(n log n)`
- **Space Complexity:** `O(1)`
- **How it works:** Iterates through each element and performs a binary search for the complement (target - current element) in the remaining part of the array.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            left, right = i + 1, len(numbers) - 1
            tmp = target - numbers[i]
            while left <= right:
                mid = left + (right - left) // 2
                if numbers[mid] == tmp:
                    return [i + 1, mid + 1]
                elif numbers[mid] < tmp:
                    left = mid + 1
                else:
                    right = mid - 1
        return []
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Hash Map** | `O(n)` | `O(n)` | Stores each number and its index in a hash map to check for the complement in constant time. |
| **Brute Force** | `O(n^2)` | `O(1)` | Checks every possible pair of indices using nested loops to find the target sum. |

---

## 5. Key Revision Takeaways

- Two pointers is optimal for sorted array problems requiring a pair sum.
- Always remember to return 1-based indices for LeetCode problem 167.
