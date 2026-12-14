# 35 - Search Insert Position

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, Binary Search
**Problem Link:** https://leetcode.com/problems/search-insert-position/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Linear Search with Array Modification
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(1)`
- **Summary:** The code scans the array linearly to find the target. If the target is missing, it appends the target, sorts the array, and scans again to return its index.

```python
class Solution(object):
    def searchInsert(self, nums, target):
        for i in range(len(nums)):
            if nums[i]==target:
                return i
            elif target not in nums:
                nums.append(target)
                nums.sort()
                for i in range(len(nums)):
                    if nums[i]==target:
                        return i
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem asks for the index of the target if present, otherwise the index where it would be inserted.
2. A simple way to solve this is to iterate through the array and check each element against the target.
3. If the target is found, return its current index immediately.
4. If the target is not found during the scan, the user decided to append it to the array, sort the array, and then scan again to find its new position.
5. This approach modifies the input array and uses sorting to determine the insertion index.

---

## 3. Optimal Solution

- **Approach:** Binary Search
- **Time Complexity:** `O(log n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Binary search efficiently narrows down the search range by half each iteration, finding the target or the correct insertion point without modifying the array or sorting.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def searchInsert(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return left
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Linear Scan** | `O(n)` | `O(1)` | Iterate through the array and return the index of the first element greater than or equal to the target, or the array length if none found. |
| **Bisect Module** | `O(log n)` | `O(1)` | Use Python's built-in bisect_left function from the bisect module to find the insertion point directly. |

---

## 5. Key Revision Takeaways

- Binary search is the optimal approach for sorted arrays, reducing time complexity from O(n) to O(log n).
- Avoid modifying the input array unless explicitly required by the problem statement.
