# 238 - Product of Array Except Self

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Array, Prefix Sum
**Problem Link:** https://leetcode.com/problems/product-of-array-except-self/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Total Product with Zero Handling
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code computes the total product of all elements once. For each element, if it is zero, it removes that zero, multiplies the remaining elements, and appends the result; otherwise it appends total product divided by the current element.

```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lst=[]
        pst=[]
        a=1
        pro=1
        for i in nums:
            pro=pro*i
        for j in nums:
            if j==0:
                pst=nums
                o=pst.index(j)
                pst.remove(j)
                for p in pst:
                    a=a*p
                lst.append(a)
                
                pst.insert(o,j)
            
            else:
                k=pro//j
                lst.append(k)
        return lst
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Compute the product of all numbers in one pass.
2. For each number, divide the total product by that number to get the product except self.
3. Handle zeros specially because division by zero is invalid: if an element is zero, remove it and multiply the rest manually.
4. Restore the zero after processing so the original list structure is preserved for subsequent iterations.
5. Append each computed value to the result list and return it.

---

## 3. Optimal Solution

- **Approach:** Prefix and Suffix Products
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** This avoids division entirely and handles all zero cases naturally. It builds left products in the output array, then traverses from the right multiplying by a running suffix product, using only constant extra space.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n
        left = 1
        for i in range(n):
            answer[i] = left
            left *= nums[i]
        right = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= right
            right *= nums[i]
        return answer
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Brute Force Nested Loops** | `O(n^2)` | `O(1)` | For each index, multiply all other elements directly. Simple but too slow for large inputs. |
| **Prefix and Suffix Arrays** | `O(n)` | `O(n)` | Precompute left and right product arrays separately, then combine them. Easier to understand but uses extra linear space. |

---

## 5. Key Revision Takeaways

- Avoid division when zeros may be present; use prefix/suffix products instead.
- The output array does not count toward extra space, so O(1) auxiliary space is achievable.
