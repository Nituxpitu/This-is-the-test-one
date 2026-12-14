# 154 - Find Minimum in Rotated Sorted Array II

**Platform:** LeetCode | **Difficulty:** Hard | **Topics:** Array, Binary Search
**Problem Link:** https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Deduplicate and Sort
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(n)`
- **Summary:** The code removes duplicates by checking membership in a list, sorts the unique elements, and returns the first element as the minimum.

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        l=[]
        for i in nums:
            if i not in l:
                l.append(i)
        l.sort()
        return l[0]
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The goal is to find the minimum value in a rotated sorted array that may contain duplicates.
2. A simple way to find the minimum is to sort the array and pick the first element.
3. To avoid sorting duplicates unnecessarily, the user first builds a list of unique elements.
4. Then they sort this unique list and return the smallest value at index 0.

---

## 3. Optimal Solution

- **Approach:** Modified Binary Search
- **Time Complexity:** `O(log n) average, O(n) worst case`
- **Space Complexity:** `O(1)`
- **Why it is better:** Uses binary search to find the minimum in O(log n) time on average by comparing the middle element with the rightmost element and shrinking the search space. It handles duplicates by decrementing the right pointer when nums[mid] equals nums[right], which is far more efficient than sorting.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            elif nums[mid] < nums[right]:
                right = mid
            else:
                right -= 1
        return nums[left]
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Linear Scan** | `O(n)` | `O(1)` | Iterates through the array once to track the minimum value. Simpler than binary search but slower for large inputs. |
| **Built-in min()** | `O(n)` | `O(1)` | Uses Python's built-in min() function to find the minimum in a single pass. Concise but does not leverage the rotated sorted property. |

---

## 5. Key Revision Takeaways

- Binary search is the optimal approach for rotated sorted array problems.
- When duplicates are present, binary search degrades to O(n) in the worst case but remains O(log n) on average.
- Avoid O(n^2) operations like 'if i not in list' inside loops for better performance.
