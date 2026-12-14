# 19 - Remove Nth Node From End of List

**Platform:** LeetCode | **Difficulty:** Medium | **Topics:** Linked List, Two Pointers
**Problem Link:** https://leetcode.com/problems/remove-nth-node-from-end-of-list/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Two-Pass Length Calculation
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Summary:** The code first counts the total number of nodes to determine the length, then traverses again to the node just before the target to remove it by adjusting pointers.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count=0
        lst=head
        while lst:
            count=count+1
            lst=lst.next
        lst=head
        nu=count-n+1
        if count==1 and n==1:
            return None
        c=1
        prev=None
        while c!=nu:
            prev=lst
            lst=lst.next
            c=c+1
        
        if prev is None:
            return lst.next 
        prev.next=lst.next
        return head
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The nth node from the end is equivalent to the (length - n + 1)th node from the start.
2. First pass: traverse the entire list to compute its length.
3. Second pass: move a pointer to the node immediately before the target node.
4. Handle the edge case where the head itself is removed by returning head.next.
5. Otherwise, link the previous node's next pointer to the node after the target.
6. Return the (possibly updated) head of the list.

---

## 3. Another Way (slower, still accepted)

- **Approach:** One-Pass Two Pointers
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **How it works:** Uses a dummy node and two pointers separated by n steps so that when the fast pointer reaches the end, the slow pointer is exactly before the target node, removing it in a single traversal.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        first = dummy
        second = dummy
        for _ in range(n + 1):
            first = first.next
        while first:
            first = first.next
            second = second.next
        second.next = second.next.next
        return dummy.next
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Stack-Based Removal** | `O(n)` | `O(n)` | Push all nodes onto a stack, then pop n nodes to expose the target's predecessor, adjust pointers, and reconstruct the list head if needed. |
| **Recursive Removal** | `O(n)` | `O(n)` | Recurse to the end of the list, count back on the unwind to identify the nth node, and skip it by returning the appropriate next node at each level. |

---

## 5. Key Revision Takeaways

- A dummy node simplifies edge cases where the head node is removed.
- The two-pointer technique removes the nth node from the end in one pass with O(1) extra space.
