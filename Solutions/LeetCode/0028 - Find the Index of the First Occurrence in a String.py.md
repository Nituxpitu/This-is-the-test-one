# 28 - Find the Index of the First Occurrence in a String

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Boyer–Moore String-Search Algorithm, Knuth–Morris–Pratt Algorithm, String, String Matching, Two Pointers, Z Algorithm
**Problem Link:** https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Sliding Window String Comparison
- **Time Complexity:** `O(n*m)`
- **Space Complexity:** `O(m)`
- **Summary:** The code maintains a rolling substring of the haystack with length equal to the needle, updating it character by character and comparing it directly to the needle to find the first match.

```python
class Solution(object):
    def strStr(self, haystack, needle):
        d = ''
        m = len(needle)
        
        for i in range(len(haystack)):
            d += haystack[i]
            
            # Keep d at most length m by dropping the leftmost character
            if len(d) > m:
                d = d[1:]
                
            # Check for a match on every step once d reaches length m
            if d == needle:
                return i - m + 1
                
        return -1
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The goal is to find the first index where needle appears in haystack.
2. A natural way is to check every possible starting position in haystack.
3. Instead of slicing haystack each time, maintain a running window string d of the last m characters.
4. Append each new character to d and drop the oldest character once its length exceeds m.
5. Whenever d matches needle, return the current index adjusted by the needle length.
6. If the loop finishes without a match, return -1.

---

## 3. Optimal Solution

- **Approach:** Knuth-Morris-Pratt Algorithm
- **Time Complexity:** `O(n + m)`
- **Space Complexity:** `O(m)`
- **Why it is better:** KMP preprocesses the needle to build a longest-prefix-suffix array, allowing the search to skip unnecessary comparisons and achieve linear time, unlike the user's repeated string comparisons.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def strStr(self, haystack, needle):
        if not needle:
            return 0
        n, m = len(haystack), len(needle)
        lps = [0] * m
        length = 0
        i = 1
        while i < m:
            if needle[i] == needle[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        i = j = 0
        while i < n:
            if haystack[i] == needle[j]:
                i += 1
                j += 1
            if j == m:
                return i - j
            elif i < n and haystack[i] != needle[j]:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        return -1
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Brute Force Slicing** | `O((n-m+1)*m)` | `O(m)` | Check every possible starting index by slicing haystack[i:i+m] and comparing it to needle; simple but slower due to repeated substring creation. |
| **Two-Pointer Character Comparison** | `O((n-m+1)*m)` | `O(1)` | For each start index, compare characters one by one without creating substrings, stopping early on mismatch; avoids extra space but remains quadratic in worst case. |
| **Rabin-Karp Rolling Hash** | `O(n + m) average` | `O(1)` | Use a rolling hash to compare substrings in constant time on average, with occasional full verification to handle hash collisions. |

---

## 5. Key Revision Takeaways

- Maintaining a rolling window string still costs O(m) per comparison due to string equality checks.
- KMP achieves true linear time by avoiding redundant character comparisons.
- For easy constraints, built-in haystack.find(needle) is the simplest accepted solution.
