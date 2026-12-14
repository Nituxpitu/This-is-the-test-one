# 4 - Median of Two Sorted Arrays

**Platform:** LeetCode | **Difficulty:** Hard | **Topics:** Array, Binary Search, Divide and Conquer
**Problem Link:** https://leetcode.com/problems/median-of-two-sorted-arrays/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Merge and Bubble Sort
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(n)`
- **Summary:** The user concatenates both arrays, sorts them using a nested-loop bubble sort, then picks the middle element(s) to compute the median.

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        j=nums1+nums2
        p=len(j)
        for i in range(p):
            for k in range(p):
                if j[i]>j[k]:
                    temp=j[i]
                    j[i]=j[k]
                    j[k]=temp
        if p%2==0:
            l=p//2
            median=(j[l-1]+j[l])/2
            return median
        else:
            l=(p//2)+1
            median=j[l-1]
            return median
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The median requires the combined elements to be in sorted order.
2. The simplest way to sort is to merge both arrays into one list.
3. A nested loop can swap adjacent out-of-order elements until the list is sorted.
4. Once sorted, the median is the middle element for odd length or the average of the two middle elements for even length.
5. Implementing this directly guarantees correctness without needing binary search logic.

---

## 3. Optimal Solution

- **Approach:** Binary Search on Partition
- **Time Complexity:** `O(log(min(m, n)))`
- **Space Complexity:** `O(1)`
- **Why it is better:** It avoids sorting entirely by partitioning the smaller array and using binary search to find the correct split where all left elements are <= all right elements, making it exponentially faster than the user's O(n^2) bubble sort.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        low, high = 0, m
        while low <= high:
            i = (low + high) // 2
            j = (m + n + 1) // 2 - i
            max_left_1 = float('-inf') if i == 0 else nums1[i - 1]
            min_right_1 = float('inf') if i == m else nums1[i]
            max_left_2 = float('-inf') if j == 0 else nums2[j - 1]
            min_right_2 = float('inf') if j == n else nums2[j]
            if max_left_1 <= min_right_2 and max_left_2 <= min_right_1:
                if (m + n) % 2 == 0:
                    return (max(max_left_1, max_left_2) + min(min_right_1, min_right_2)) / 2.0
                else:
                    return max(max_left_1, max_left_2)
            elif max_left_1 > min_right_2:
                high = i - 1
            else:
                low = i + 1
        return 0.0
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Linear Two-Pointer Merge** | `O(m + n)` | `O(1)` | Merge the two sorted arrays with two pointers up to the median index, tracking only the last one or two values needed, avoiding full sorting and extra space. |
| **Built-in Timsort Merge** | `O((m+n) log(m+n))` | `O(m+n)` | Concatenate both arrays and use Python's built-in sort, then compute the median; simpler than bubble sort but still slower than binary search. |

---

## 5. Key Revision Takeaways

- Bubble sort on the merged array is correct but far too slow for large inputs.
- The optimal solution uses binary search on the smaller array to find the median partition in logarithmic time.
- Always prefer O(log(min(m,n))) over O(n^2) for hard array problems on LeetCode.
