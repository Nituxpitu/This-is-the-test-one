# 287 - Find the Duplicate Number

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Binary Search, Bit Manipulation, Floyd's Cycle Finding Algorithm, Pigeonhole Principle, Two Pointers
**Problem Link:** https://leetcode.com/problems/find-the-duplicate-number/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Sorting and Adjacent Comparison
- **Time Complexity:** `O(n log n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code sorts the array and then iterates through it to find the first pair of adjacent equal elements, returning that value as the duplicate.

```python
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums.sort()
        n=len(nums)
        for i in range(n):
            if nums[i]==nums[i+1]:
                return nums[i]
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem guarantees exactly one duplicate number in an array of n+1 integers ranging from 1 to n.
2. Sorting the array will place any duplicate values next to each other.
3. A single linear scan after sorting can identify the duplicate by comparing each element with its immediate successor.
4. Returning the first match found satisfies the requirement to find the duplicate number.

---

## 3. Optimal Solution

- **Approach:** Floyd's Tortoise and Hare (Cycle Detection)
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** This approach treats the array values as pointers to indices, forming a linked list with a cycle caused by the duplicate. It finds the cycle entrance in linear time and constant space, which is faster than sorting and does not modify the input array.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = nums[0]
        fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Binary Search on Value Range** | `O(n log n)` | `O(1)` | Counts how many numbers are less than or equal to a mid value to narrow down the duplicate without sorting or extra space. |
| **Negative Marking** | `O(n)` | `O(1)` | Uses the array itself as a hash map by negating values at indices corresponding to seen numbers; modifies the input array. |

---

## 5. Key Revision Takeaways

- Sorting is simple but not optimal for this problem; cycle detection achieves O(n) time and O(1) space.
- Floyd's algorithm works because the array can be viewed as a linked list where the duplicate creates a cycle.
