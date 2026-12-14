# 20 - Valid Parentheses

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Bracket Sequences, Stack, String
**Problem Link:** https://leetcode.com/problems/valid-parentheses/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Stack with Hash Map
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code uses a stack to track opening brackets and a dictionary to map closing brackets to their corresponding opening brackets. It iterates through the string once, pushing opening brackets onto the stack and popping when a matching closing bracket is found.

```python
class Solution:
    def isValid(self, s: str) -> bool:
        dic={')':'(',']':'[','}':'{'}
        p=['{','(','[']
        m=0
        j=len(s)
        l=[]
        i=0
        for i in s:
            if i in dic:
                if l and l[-1]==dic[i]:
                    l.pop()
                else:
                    return False
            else:
                l.append(i)
        if len(l)==0:
            return True
        else:
            return False
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The key observation is that valid parentheses require matching pairs in correct nested order, which naturally suggests using a stack.
2. A dictionary mapping closing brackets to opening brackets allows O(1) lookup to verify matches.
3. Iterate through each character: if it's a closing bracket, check if the stack top matches; otherwise push opening brackets onto the stack.
4. After processing all characters, the string is valid only if the stack is empty.
5. Unused variables like m, j, p, and i were likely left over from an earlier draft but don't affect correctness.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Repeated String Replacement
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(n)`
- **How it works:** This approach repeatedly removes valid pairs like '()', '[]', and '{}' from the string until no more can be removed. If the string becomes empty, it's valid. It's slower because each replacement scans the string and may require multiple passes.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def isValid(self, s: str) -> bool:
        while '()' in s or '[]' in s or '{}' in s:
            s = s.replace('()', '').replace('[]', '').replace('{}', '')
        return s == ''
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Two-Pointer with Preprocessing** | `O(n^2)` | `O(n)` | Convert string to list, use two pointers to find and remove adjacent matching pairs iteratively. Slower due to repeated list modifications and shifting. |
| **Recursive Descent Parsing** | `O(n)` | `O(n)` | Use recursion to match brackets by consuming characters. Elegant but uses call stack space and is more complex than iterative stack. |

---

## 5. Key Revision Takeaways

- Stack is the natural data structure for nested matching problems like valid parentheses.
- Time complexity O(n) and space O(n) is optimal for this problem since every character must be examined.
- A hash map provides O(1) lookup for matching closing to opening brackets.
