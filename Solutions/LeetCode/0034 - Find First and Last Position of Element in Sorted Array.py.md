# 34 - Find First and Last Position of Element in Sorted Array

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search
**Problem Link:** https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Linear Scan
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code checks if the target exists, then iterates through the array to collect all indices where the target appears, returning the first and last index.

```python
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        l=[]
        m=[]
        if target not in nums:
            return [-1,-1]
        for i in range(len(nums)):
            if nums[i]==target:
                l.append(i)
            else:
                continue
        m=[l[0],l[-1]]
        return m
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. First, check if the target is present in the array to handle the missing case.
2. Since the array is sorted, all occurrences of the target will be contiguous.
3. Iterate through the array and store every index where the element equals the target.
4. Return the first and last elements of the collected indices list.

---

## 3. Optimal Solution

- **Approach:** Binary Search
- **Time Complexity:** `O(log n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Uses two binary searches to find the leftmost and rightmost positions of the target, which is significantly faster than scanning the entire array.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def findLeft():
            l, r = 0, len(nums) - 1
            idx = -1
            while l <= r:
                mid = (l + r) // 2
                if nums[mid] >= target:
                    r = mid - 1
                else:
                    l = mid + 1
                if nums[mid] == target:
                    idx = mid
            return idx

        def findRight():
            l, r = 0, len(nums) - 1
            idx = -1
            while l <= r:
                mid = (l + r) // 2
                if nums[mid] <= target:
                    l = mid + 1
                else:
                    r = mid - 1
                if nums[mid] == target:
                    idx = mid
            return idx

        return [findLeft(), findRight()]
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Python List Methods** | `O(n)` | `O(1)` | Uses nums.index(target) for the first occurrence and a reversed search for the last occurrence. |
| **Two Pointers** | `O(n)` | `O(1)` | Uses two pointers starting from both ends of the array moving inward until they find the target. |

---

## 5. Key Revision Takeaways

- Binary search is the optimal approach for sorted arrays to achieve O(log n) time complexity.
- Avoid using 'target in nums' followed by a loop, as it performs multiple linear passes over the data.
