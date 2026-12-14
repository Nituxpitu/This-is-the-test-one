# 153 - Find Minimum in Rotated Sorted Array

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search
**Problem Link:** https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Linear Scan
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates through every element in the array, tracking the smallest value seen so far and returning it at the end.

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        num=nums[0]
        for i in nums:
            if i<num:
                num=i
            else:
                continue
        return num
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem asks for the minimum value in a rotated sorted array.
2. A simple way to find the minimum is to check every element in the list.
3. Initialize a variable with the first element of the array.
4. Loop through all elements and update the variable whenever a smaller element is found.
5. Return the variable after the loop completes.

---

## 3. Optimal Solution

- **Approach:** Binary Search
- **Time Complexity:** `O(log n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Binary search exploits the sorted property of the rotated array to discard half of the search space in each step, significantly reducing the time complexity compared to the linear scan.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Built-in min function** | `O(n)` | `O(1)` | Uses Python's built-in min() function to find the minimum value in the list, which is implemented in C and highly optimized. |
| **Sorting** | `O(n log n)` | `O(1) or O(n)` | Sorts the array and returns the first element, which is inefficient for this problem but straightforward. |

---

## 5. Key Revision Takeaways

- Rotated sorted arrays can be searched efficiently using binary search in O(log n) time.
- Linear scans are simple but suboptimal when the input has a sorted structure that can be exploited.
