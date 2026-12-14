# 13 - Roman to Integer

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Hash Table, Math, String
**Problem Link:** https://leetcode.com/problems/roman-to-integer/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Subtractive Notation Expansion
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code normalizes subtractive Roman pairs like IV and IX into additive equivalents such as IIII and VIIII using string replacements, then sums the values of all characters using a lookup table.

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

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Roman numerals use subtractive notation where a smaller symbol before a larger one means subtraction.
2. If all subtractive pairs are expanded into their additive forms, the problem reduces to simply summing symbol values.
3. Use a dictionary to map each Roman character to its integer value.
4. Apply chained string replacements for all six subtractive cases: IV, IX, XL, XC, CD, CM.
5. Iterate through the transformed string and accumulate the total value.
6. Return the accumulated integer.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Right-to-Left Single Pass
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **How it works:** This approach avoids creating a new string and uses O(1) extra space by scanning from right to left, adding values when the current symbol is greater than or equal to the previous one and subtracting otherwise.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def romanToInt(self, s: str) -> int:
        translations = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        total = 0
        prev_value = 0
        for char in reversed(s):
            value = translations[char]
            if value < prev_value:
                total -= value
            else:
                total += value
            prev_value = value
        return total
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Left-to-Right with Lookahead** | `O(n)` | `O(1)` | Scan left to right; if the current value is less than the next value, subtract it, otherwise add it. Handles subtractive pairs without string mutation. |
| **Regex Tokenization** | `O(n)` | `O(n)` | Use regular expressions to match subtractive pairs first, then single symbols, summing their mapped values. More declarative but slower due to regex overhead. |

---

## 5. Key Revision Takeaways

- Expanding subtractive notation into additive form turns Roman-to-Integer into a simple summation.
- A right-to-left single pass achieves O(n) time and O(1) space without allocating a new string.
- String replacement is clean and readable but uses extra space proportional to input length.
