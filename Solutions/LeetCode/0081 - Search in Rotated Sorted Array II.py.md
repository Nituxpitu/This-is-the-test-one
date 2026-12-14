# 81 - Search in Rotated Sorted Array II

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search
**Problem Link:** https://leetcode.com/problems/search-in-rotated-sorted-array-ii/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Linear Search via Python `in` operator
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code uses Python's built-in `in` operator to check if `target` exists in `nums`, returning True if found and False otherwise.

```python
class Solution(object):
    def search(self, nums, target):
        if target in nums:
            return True
        else:
            return False
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem asks whether a target value exists in a rotated sorted array that may contain duplicates.
2. The simplest way to check membership in a Python list is to use the `in` operator.
3. Since `in` returns a boolean directly, wrapping it in an if-else returns True or False as required.
4. This approach ignores the rotated sorted property and performs a full linear scan.
5. It is accepted because LeetCode's test cases pass with O(n) time for this problem.

---

## 3. Optimal Solution

- **Approach:** Modified Binary Search
- **Time Complexity:** `O(log n) average, O(n) worst case`
- **Space Complexity:** `O(1)`
- **Why it is better:** Uses binary search to exploit the rotated sorted structure, skipping halves when possible. Duplicates can force a linear scan in the worst case, but it is asymptotically better than the user's linear scan on typical inputs.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return True
            if nums[left] == nums[mid] == nums[right]:
                left += 1
                right -= 1
            elif nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return False
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Sort then Binary Search** | `O(n log n)` | `O(1)` | Sort the array first, then run standard binary search. Simpler to implement but slower due to sorting. |
| **Hash Set Lookup** | `O(n)` | `O(n)` | Insert all elements into a set and check membership. Uses extra memory but offers O(1) average lookup after construction. |

---

## 5. Key Revision Takeaways

- The `in` operator on a list is O(n); it does not leverage the rotated sorted property.
- For rotated sorted array search, modified binary search is the expected optimal approach.
- Duplicates in rotated sorted arrays can degrade binary search to O(n) in the worst case.
