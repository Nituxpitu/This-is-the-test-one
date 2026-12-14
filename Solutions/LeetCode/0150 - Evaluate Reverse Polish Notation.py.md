# 150 - Evaluate Reverse Polish Notation

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Math, Stack
**Problem Link:** https://leetcode.com/problems/evaluate-reverse-polish-notation/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Stack-based RPN Evaluation
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The user iterates through tokens, pushing operands onto a stack and applying operators to the top two elements, pushing the result back.

```python
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
    
        lst=[]
        mst=["+","-","/","*"]
        for i in tokens:
            if i not in mst:
                lst.append(int(i))
            elif i=="+":
                x=len(lst)
                ans=lst[x-2]+lst[x-1]
                lst.pop()
                lst.pop()
                lst.append(ans)
            elif i=="-":
                x=len(lst)
                ans=lst[x-2]-lst[x-1]
                
                lst.pop()
                lst.pop()
                lst.append(ans)
            elif i=="*":
                x=len(lst)
                ans=lst[x-2]*lst[x-1]
                lst.pop()
                lst.pop()
                lst.append(ans)
            else:
                x=len(lst)
                ans=int(lst[x-2]/lst[x-1])
                lst.pop()
                lst.pop()
                lst.append(ans)
        return lst[0]
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Reverse Polish Notation is evaluated naturally using a stack: operands are stored until an operator appears.
2. When an operator is encountered, pop the last two operands, apply the operation, and push the result back.
3. Division must truncate toward zero, so use int(a / b) instead of integer division.
4. Repeat for all tokens; the final stack contains the single answer.
5. This yields linear time and linear space complexity.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Recursive RPN Evaluation
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **How it works:** Uses recursion and an index pointer instead of an explicit stack. It processes tokens from the end, recursively evaluating operands before applying operators. It is less optimal in practice due to recursion overhead and call stack usage, but still correct and accepted.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        self.i = len(tokens) - 1
        def eval_expr():
            token = tokens[self.i]
            self.i -= 1
            if token in {"+", "-", "*", "/"}:
                right = eval_expr()
                left = eval_expr()
                if token == "+":
                    return left + right
                elif token == "-":
                    return left - right
                elif token == "*":
                    return left * right
                else:
                    return int(left / right)
            else:
                return int(token)
        return eval_expr()
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Expression Tree Construction** | `O(n)` | `O(n)` | Builds a binary expression tree from RPN tokens, then evaluates it recursively. More overhead than a stack but demonstrates tree-based parsing. |
| **Two-Pass Evaluation with Index Tracking** | `O(n^2)` | `O(n)` | Repeatedly scans the token list to find the first operator with two preceding operands, evaluates it, and replaces the three tokens with the result. Much slower due to repeated scans and list modifications. |

---

## 5. Key Revision Takeaways

- RPN evaluation is a classic stack application with O(n) time and O(n) space.
- Use int(a / b) for division to ensure truncation toward zero in Python.
- Recursive and tree-based alternatives exist but add unnecessary overhead for this problem.
