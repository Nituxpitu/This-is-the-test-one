# 49 - Group Anagrams

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Hash Table, Sorting, String
**Problem Link:** https://leetcode.com/problems/group-anagrams/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Character Count Hashing
- **Time Complexity:** `O(n * k)`
- **Space Complexity:** `O(n * k)`
- **Summary:** The code groups anagrams by counting character frequencies for each string and using the count tuple as a hash map key.

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
     
        res=defaultdict(list)
        for s in strs:
            count=[0]*26
            for c in s:
                count[ord(c)-ord("a")]+=1
            res[tuple(count)].append(s)

        return list(res.values())
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Anagrams have identical character frequency distributions.
2. Use a fixed-size array of length 26 to count occurrences of each lowercase letter in a string.
3. Convert the count array to a tuple so it can be used as a dictionary key.
4. Append each string to the list corresponding to its count tuple key.
5. Return all grouped lists from the dictionary values.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Sorted String Key
- **Time Complexity:** `O(n * k log k)`
- **Space Complexity:** `O(n * k)`
- **How it works:** Sorts each string and uses the sorted string as the hash map key. Simpler to implement but slower due to sorting each word.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            key = ''.join(sorted(s))
            res[key].append(s)
        return list(res.values())
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Prime Product Hashing** | `O(n * k)` | `O(n * k)` | Assigns a unique prime to each letter and uses the product of primes as the key. Risk of integer overflow for long strings. |
| **Brute Force Pairwise Comparison** | `O(n^2 * k)` | `O(n * k)` | Compares every pair of strings to check if they are anagrams and groups them. Too slow for large inputs. |

---

## 5. Key Revision Takeaways

- Character count tuples avoid sorting and achieve linear time per string.
- Tuples are hashable and work well as dictionary keys for grouping.
