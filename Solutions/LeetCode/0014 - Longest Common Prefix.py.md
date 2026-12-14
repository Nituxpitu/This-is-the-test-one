# 14 - Longest Common Prefix

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Array, String, Trie
**Problem Link:** https://leetcode.com/problems/longest-common-prefix/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Sort and Compare First-Last
- **Time Complexity:** `O(n log n * m)`
- **Space Complexity:** `O(1)`
- **Summary:** Sorts the strings lexicographically, then compares only the first and last strings character by character to build the common prefix.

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

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The longest common prefix of all strings must be shared by the lexicographically smallest and largest strings after sorting.
2. Sorting the array brings the most different strings to the ends, so comparing just strs[0] and strs[-1] is sufficient.
3. Iterate through characters of the first string while they match the corresponding character in the last string.
4. Stop at the first mismatch or when the first string ends, returning the accumulated prefix.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Vertical Scanning
- **Time Complexity:** `O(n * m)`
- **Space Complexity:** `O(1)`
- **How it works:** Compares characters column by column across all strings. It avoids sorting and stops early on mismatch, making it faster than the user's approach for large inputs.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""
        for i in range(len(strs[0])):
            c = strs[0][i]
            for s in strs[1:]:
                if i >= len(s) or s[i] != c:
                    return strs[0][:i]
        return strs[0]
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Horizontal Scanning** | `O(n * m)` | `O(1)` | Takes the first string as the initial prefix and iteratively shortens it by comparing with each subsequent string. |
| **Trie** | `O(n * m)` | `O(n * m)` | Inserts all strings into a trie and traverses until a node has more than one child or marks the end of a word. |

---

## 5. Key Revision Takeaways

- Sorting reduces LCP to comparing only the first and last strings.
- Vertical scanning is usually faster because it avoids the O(n log n) sorting step.
- Always handle empty input and strings of different lengths to avoid index errors.
