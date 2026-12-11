# 14 - Longest Common Prefix

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, String, Trie
**Problem Link:** https://leetcode.com/problems/longest-common-prefix/

---

## 1. Your Solution

- **Approach:** Sorting + First-Last Comparison
- **Time Complexity:** `O(n log n * m)`
- **Space Complexity:** `O(m)`
- **Summary:** Sorts strings lexicographically, then compares the first and last strings character by character until a mismatch, because any common prefix must be shared by these extremes.

```python
class Solution:
    def longestCommonPrefix(self, strs):
        strs.sort()
        s = ""
        i = 0
        length = len(strs)

        while i < len(strs[0]):
            if strs[0][i] == strs[length - 1][i]:
                s += strs[0][i]
            else:
                break
            i += 1

        return s
```

---

## 2. Optimal Solution

- **Approach:** Horizontal Scanning
- **Time Complexity:** `O(n * m)`
- **Space Complexity:** `O(m)`
- **Why it is better:** Scanning each string once against the current prefix is O(n*m) in total characters and avoids the O(n log n * m) sorting cost, achieving the optimal linear bound with early exit when the prefix becomes empty.

```python
class Solution:
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""
        prefix = strs[0]
        for s in strs[1:]:
            i = 0
            while i < len(prefix) and i < len(s) and prefix[i] == s[i]:
                i += 1
            prefix = prefix[:i]
            if not prefix:
                break
        return prefix
```

---

## 3. Different Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Vertical Scanning** | `O(n * m)` | `O(m)` | Check column i across all strings against the first string's character and stop at the first mismatching column. Same optimal bound as horizontal scanning but accesses strings column-wise. |
| **Binary Search on Length** | `O(n * m * log m)` | `O(m)` | Binary search the longest prefix length L such that every string starts with strs[0][:L]. Adds a log factor but prefix checks can be batched or parallelized. |
| **Trie** | `O(n * m)` | `O(n * m)` | Insert all strings into a trie and walk down while a node has exactly one child and is not terminal. Space-heavy but reusable for many LCP queries on a static set. |

---

## 4. Key Revision Takeaways

- After sorting, LCP of all strings equals LCP of the first and last strings due to lexicographic order.
- Horizontal scanning achieves optimal O(total characters) time without sorting overhead and exits early on empty prefix.
- Handle edge cases: empty list, single string, and an empty string in the list.
