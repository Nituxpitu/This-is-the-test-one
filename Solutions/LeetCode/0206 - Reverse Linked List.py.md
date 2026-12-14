# 206 - Reverse Linked List

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Linked List, Recursion
**Problem Link:** https://leetcode.com/problems/reverse-linked-list/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Iterative Pointer Reversal
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code iterates through the list once, reversing each node's next pointer to point to the previous node while tracking current and previous nodes.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr=head
        prev=None
        while curr:
            next_node=curr.next
            curr.next=prev
            prev=curr
            curr=next_node
        return prev
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The key observation is that reversing a singly linked list requires changing each node's next pointer to point backward instead of forward.
2. To avoid losing the rest of the list when overwriting curr.next, store curr.next in a temporary variable first.
3. Initialize prev as None because the new tail should point to None, and curr as head to start traversal.
4. In each iteration, save next_node, reverse curr.next to prev, then advance prev and curr forward by one node.
5. When curr becomes None, prev holds the new head of the reversed list, so return prev.
6. This single pass uses only a few pointer variables, achieving O(n) time and O(1) extra space.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Recursive Pointer Reversal
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **How it works:** Recursively reverse the rest of the list starting from head.next, then adjust pointers so head.next.next points back to head and head.next becomes None. This is less optimal than the iterative approach due to O(n) recursion stack space, but still accepted within limits.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        new_head = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return new_head
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Stack-based Reversal** | `O(n)` | `O(n)` | Push all nodes onto a stack, then pop them to rebuild the list in reverse order. Simple but uses extra O(n) space for the stack. |
| **Value Swap from Both Ends** | `O(n^2)` | `O(1)` | Repeatedly find the k-th node from start and end and swap their values. Very slow due to repeated traversal, but uses no extra space. |

---

## 5. Key Revision Takeaways

- Iterative reversal with prev/curr/next pointers is optimal: O(n) time and O(1) space.
- Always save curr.next before overwriting it to avoid losing the rest of the list.
