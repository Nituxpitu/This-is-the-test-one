# 27 - Remove Element

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, Two Pointers
**Problem Link:** https://leetcode.com/problems/remove-element/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Two Pointers (Slow-Fast)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code uses a slow pointer k to track where the next valid element should be written, while a fast pointer i scans the array. Elements not equal to val are copied forward, and k is incremented only for kept elements.

```python
class Solution(object):
    def removeElement(self, nums, val) :
        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        
        return k
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The goal is to remove all occurrences of val in-place and return the new length.
2. A single pass through the array is sufficient to identify which elements to keep.
3. Use one pointer i to read every element and another pointer k to write kept elements to the front.
4. Whenever nums[i] is not val, copy it to nums[k] and increment k.
5. After the scan, the first k elements contain all non-val values, so return k.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Two Pointers from Ends
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **How it works:** This approach swaps elements equal to val with elements from the end of the array, reducing writes when val is rare. It is still O(n) time and O(1) space but differs from the user's overwrite-forward method.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def removeElement(self, nums, val):
        i = 0
        n = len(nums)
        while i < n:
            if nums[i] == val:
                nums[i] = nums[n - 1]
                n -= 1
            else:
                i += 1
        return n
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **List Comprehension Rebuild** | `O(n)` | `O(n)` | Build a new list of kept elements and assign it back to nums[:]. This is simple but uses extra O(n) space, violating the in-place requirement. |
| **Repeated remove() Calls** | `O(n^2)` | `O(1)` | Call nums.remove(val) in a loop until val is absent. Each removal shifts elements, making it quadratic in the worst case. |

---

## 5. Key Revision Takeaways

- Use a slow pointer to write kept elements and a fast pointer to scan the array for O(n) time and O(1) extra space.
- The returned length k tells the judge how many of the first k elements are valid; values beyond k are ignored.
