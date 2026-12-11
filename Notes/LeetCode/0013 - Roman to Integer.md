# 13 - Roman to Integer

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Hash Table, Math, String
**Problem Link:** https://leetcode.com/problems/roman-to-integer/

---

## 1. Your Solution

- **Approach:** replace pairs
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code first expands subtractive pairs (e.g., IV → IIII) into repeated characters, then iterates summing each character's value from a lookup table.

```python
class Solution:
    def romanToInt(self, s):
        translations = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        number = 0
        s = s.replace("IV", "IIII").replace("IX", "VIIII")
        s = s.replace("XL", "XXXX").replace("XC", "LXXXX")
        s = s.replace("CD", "CCCC").replace("CM", "DCCCC")
        for char in s:
            number += translations[char]
        return number
```

---

## 2. Optimal Solution

- **Approach:** single pass greedy
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** It processes the string in one pass using a hash map, adding values and subtracting when a smaller value precedes a larger one, requiring only constant extra space.

```python
class Solution:
    def romanToInt(self, s):
        roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        prev = 0
        for ch in reversed(s):
            val = roman[ch]
            if val < prev:
                total -= val
            else:
                total += val
            prev = val
        return total
```

---

## 3. Different Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **look-ahead greedy** | `O(n)` | `O(1)` | Iterate once, comparing each symbol with the next; if current < next subtract, else add, achieving linear time and constant space. |
| **stack based** | `O(n)` | `O(n)` | Push each character onto a stack, then pop and compute the total by handling subtraction when a smaller value is below a larger one, using linear time and extra space proportional to input size. |

---

## 4. Key Revision Takeaways

- Use a hashmap and a single pass to achieve O(1) extra space.
- Expand subtractive pairs only when necessary; otherwise process directly.
