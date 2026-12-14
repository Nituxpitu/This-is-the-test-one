# 88 - Merge Sorted Array

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, Sorting, Two Pointers
**Problem Link:** https://leetcode.com/problems/merge-sorted-array/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Copy and Sort
- **Time Complexity:** `O((m+n) log(m+n))`
- **Space Complexity:** `O(1)`
- **Summary:** Copies nums2 into the empty slots of nums1 and then sorts the entire array in-place.

```python
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        for i in range(n):
            nums1[m+i]=nums2[i]
        nums1.sort()
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem requires merging two sorted arrays into nums1, which has enough space at the end.
2. The simplest way to fill nums1 is to copy all elements from nums2 into the trailing empty positions.
3. After copying, the combined array is unsorted, so calling sort() will arrange all elements correctly.
4. This approach satisfies the in-place modification requirement without needing complex pointer logic.

---

## 3. Optimal Solution

- **Approach:** Three Pointers from End
- **Time Complexity:** `O(m+n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Fills nums1 from the back using three pointers, comparing the largest remaining elements of both arrays and placing the larger one at the current end position. This avoids overwriting unprocessed elements in nums1 and achieves linear time.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        p1 = m - 1
        p2 = n - 1
        p = m + n - 1
        while p1 >= 0 and p2 >= 0:
            if nums1[p1] > nums2[p2]:
                nums1[p] = nums1[p1]
                p1 -= 1
            else:
                nums1[p] = nums2[p2]
                p2 -= 1
            p -= 1
        while p2 >= 0:
            nums1[p] = nums2[p2]
            p2 -= 1
            p -= 1
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Insertion Sort Style** | `O(m*n)` | `O(1)` | Copies nums2 into nums1 and then performs insertion sort passes to place each new element in its correct position among the already sorted elements. |
| **Extra Array Merge** | `O(m+n)` | `O(m+n)` | Merges both arrays into a new temporary list using two pointers, then copies the result back into nums1. |

---

## 5. Key Revision Takeaways

- Since both input arrays are already sorted, merging can be done in O(m+n) time without sorting the whole array.
- Filling nums1 from the end prevents overwriting values that have not yet been compared.
