# 162 - Find Peak Element

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search
**Problem Link:** https://leetcode.com/problems/find-peak-element/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Linear Scan via Max
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** Finds the maximum value in the array using max(), then returns its first index with index(). Since a maximum element is always a peak, this satisfies the problem requirements.

```python
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        j=max(nums)
        return nums.index(j)
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. A peak element is any element greater than its neighbors, and the global maximum always qualifies as a peak.
2. The simplest way to find a peak is to find the largest element in the array.
3. Use Python's built-in max() to get the maximum value.
4. Use list.index() to return the position of that maximum value.
5. This avoids writing manual comparison logic and is concise.

---

## 3. Optimal Solution

- **Approach:** Binary Search
- **Time Complexity:** `O(log n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Binary search exploits the fact that comparing nums[mid] with nums[mid+1] tells you which side a peak must exist on, reducing the search space by half each iteration. This beats the user's O(n) linear scan.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[mid + 1]:
                right = mid
            else:
                left = mid + 1
        return left
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Linear Scan with Neighbor Checks** | `O(n)` | `O(1)` | Iterate through each element and check if it is greater than its neighbors (treating out-of-bounds as negative infinity). Returns the first peak found. Simpler conceptually but still O(n). |
| **Divide and Conquer** | `O(log n)` | `O(log n)` | Recursively check the middle element and recurse into the half containing a larger neighbor. Same time complexity as binary search but uses recursion stack space. |

---

## 5. Key Revision Takeaways

- The global maximum is always a valid peak, but finding it takes O(n).
- Binary search finds a peak in O(log n) by comparing mid with mid+1 and discarding half the array.
- For 'find any peak' problems, you do not need to examine every element.
