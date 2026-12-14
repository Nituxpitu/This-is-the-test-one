# 242 - Valid Anagram

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Hash Table, Sorting, String
**Problem Link:** https://leetcode.com/problems/valid-anagram/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Sorting
- **Time Complexity:** `O(n log n)`
- **Space Complexity:** `O(n)`
- **Summary:** Convert both strings to lists, sort them, and compare for equality.

```python
class Solution(object):
    def isAnagram(self, s, t):
        l=list(s)
        m=list(t)
        l.sort()
        m.sort()
        if l==m:
            return True
        else:
            return False
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Two strings are anagrams if they contain exactly the same characters in any order.
2. Sorting both strings puts characters in a canonical order, making direct comparison possible.
3. Convert strings to lists because Python strings are immutable and cannot be sorted in place.
4. Sort both lists and check if they are identical.
5. Return True if equal, otherwise False.

---

## 3. Optimal Solution

- **Approach:** Hash Map Frequency Count
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Counts character frequencies using a fixed-size array (26 lowercase letters) instead of sorting, achieving linear time and constant space.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        count = [0] * 26
        for ch in s:
            count[ord(ch) - ord('a')] += 1
        for ch in t:
            count[ord(ch) - ord('a')] -= 1
        for c in count:
            if c != 0:
                return False
        return True
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Dictionary Frequency Count** | `O(n)` | `O(k)` | Uses a hash map to count characters for arbitrary character sets, trading slightly more space for generality. |
| **Brute Force Character Removal** | `O(n^2)` | `O(n)` | For each character in s, find and remove one matching occurrence from t; if all match, they are anagrams. |

---

## 5. Key Revision Takeaways

- Sorting is simple but O(n log n); frequency counting is O(n) and optimal for anagram checks.
- For lowercase English letters, a fixed-size array of size 26 gives O(1) extra space.
