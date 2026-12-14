# 1 - Two Sum

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, Hash Table
**Problem Link:** https://leetcode.com/problems/two-sum/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Brute Force Nested Loops
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates over every pair of indices using two nested loops and returns the first pair whose values sum to the target.

```python
class Solution(object):
    def twoSum(self, nums, target):
        for j in range(0,len(nums)+1):
            for i in range(j+1,len(nums)):
                if nums[j]+nums[i]==target:
                    l=[j,i]
                    return l
            
        
        
        
        
        
        
        
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem asks for two indices whose values add up to a target.
2. A straightforward way is to check every possible pair of indices.
3. Use an outer loop for the first index and an inner loop for all subsequent indices.
4. If the sum matches the target, return the pair immediately.
5. No extra data structure is needed, so space usage stays constant.

---

## 3. Optimal Solution

- **Approach:** Hash Map One Pass
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Why it is better:** Stores each number's index in a hash map while iterating. For each element, it checks whether the complement (target - num) was already seen, allowing the answer to be found in a single pass instead of checking all pairs.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Sorting with Two Pointers** | `O(n log n)` | `O(n)` | Sorts a copy of the array with original indices, then uses two pointers to find the pair. Slower than the hash map due to sorting, but avoids extra hash map lookups. |
| **Brute Force with Early Termination** | `O(n^2)` | `O(1)` | Checks all pairs like the user's code but uses a cleaner loop structure. It is simpler but still quadratic and less efficient than the optimal hash map solution. |

---

## 5. Key Revision Takeaways

- Nested loops give O(n^2) time, which is acceptable for small inputs but not optimal.
- A hash map reduces Two Sum to O(n) time by trading O(n) space for fast complement lookups.
- Always consider time-space trade-offs when an accepted brute force can be improved.
