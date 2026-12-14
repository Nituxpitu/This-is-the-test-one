# 33 - Search in Rotated Sorted Array

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search
**Problem Link:** https://leetcode.com/problems/search-in-rotated-sorted-array/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Linear Search
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates through every element in the array and returns the index if the target is found; otherwise, it returns -1.

```python
class Solution(object):
    def search(self, nums, target):
        for i in range(len(nums)):
            if nums[i]==target:
                return i
        else:
            return -1
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem asks to find the index of a target value in an array.
2. The simplest way to find a value is to check each element one by one.
3. If the current element equals the target, return its index immediately.
4. If the loop finishes without finding the target, return -1.

---

## 3. Optimal Solution

- **Approach:** Modified Binary Search
- **Time Complexity:** `O(log n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Instead of scanning every element, it uses binary search to determine which half of the array is sorted and whether the target lies within that sorted half, reducing the search space by half each iteration.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Find Pivot then Binary Search** | `O(log n)` | `O(1)` | First find the index of the smallest element (pivot) using binary search, then perform a standard binary search on the appropriate segment of the array. |
| **Hash Map Lookup** | `O(n)` | `O(n)` | Store each element and its index in a dictionary during a single pass, then retrieve the target's index in constant time. |

---

## 5. Key Revision Takeaways

- Linear search is simple but inefficient for sorted or rotated sorted arrays.
- Binary search can be adapted to rotated arrays by identifying the sorted half at each step.
- Always aim for O(log n) time complexity when dealing with sorted data structures.
