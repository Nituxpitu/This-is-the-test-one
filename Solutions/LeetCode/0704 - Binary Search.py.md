# 704 - Binary Search

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, Binary Search
**Problem Link:** https://leetcode.com/problems/binary-search/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Linear Search
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates through every element in the array and returns the index if the target is found, otherwise it returns -1.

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

1. The problem asks to find the index of a target in an array.
2. A simple way to find an element is to check each element one by one.
3. Loop through the array using a for loop and compare each element with the target.
4. Return the index immediately upon finding a match.
5. If the loop finishes without finding the target, return -1.

---

## 3. Optimal Solution

- **Approach:** Binary Search
- **Time Complexity:** `O(log n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Since the input array is sorted, binary search repeatedly halves the search space, making it significantly faster than linear search for large inputs.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Recursive Binary Search** | `O(log n)` | `O(log n)` | Uses recursion to divide the search interval in half, trading constant space for call stack overhead. |
| **Built-in index method** | `O(n)` | `O(1)` | Uses Python's list.index() method to find the target, handling the ValueError if the target is not present. |

---

## 5. Key Revision Takeaways

- Always check if the input is sorted; if it is, binary search is usually the optimal approach.
- Linear search is O(n) while binary search is O(log n), making a huge difference for large datasets.
