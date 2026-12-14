# 128 - Longest Consecutive Sequence

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Hash Table, Union-Find
**Problem Link:** https://leetcode.com/problems/longest-consecutive-sequence/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Sorting and Deduplication
- **Time Complexity:** `O(n log n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code removes duplicates via a set, sorts the unique numbers, then iterates once to track the longest run of consecutive integers.

```python
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums.sort()
        tums=[]
        tums = sorted(set(nums))
        funs=[]
        a=1
        for i in range(len(tums)-1):
            
            if tums[i+1]==tums[i]+1 :
                a=a+1
            else:
                funs.append(a)
                a=1
        funs.append(a)
        return max(funs)
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Sorting the array makes consecutive numbers adjacent, so a single pass can count streaks.
2. Duplicates would break the +1 check, so convert to a set first to keep only unique values.
3. Iterate through the sorted unique list, incrementing a counter when the next number is exactly one more than the current.
4. Reset the counter when the sequence breaks and store each finished streak length.
5. Return the maximum streak length found.

---

## 3. Optimal Solution

- **Approach:** Hash Set Sequence Expansion
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Why it is better:** It avoids sorting entirely by storing all numbers in a set and only expanding from numbers that are the start of a sequence (num - 1 not in set), ensuring each element is visited at most twice.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:
                current_num = num
                current_streak = 1

                while current_num + 1 in num_set:
                    current_num += 1
                    current_streak += 1

                longest = max(longest, current_streak)

        return longest
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Union-Find** | `O(n α(n))` | `O(n)` | Union each number with num + 1 if present, then find the largest component size; near-linear but with higher constant factors than the hash set method. |
| **Brute Force with Linear Search** | `O(n^2)` | `O(1)` | For each number, repeatedly check if num + 1 exists in the original list using linear search; simple but too slow for large inputs. |

---

## 5. Key Revision Takeaways

- Sorting gives an easy O(n log n) solution, but the optimal approach uses a hash set for O(n) time.
- Only start counting a sequence from its smallest element (num - 1 not present) to avoid redundant work.
