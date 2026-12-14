# 21 - Merge Two Sorted Lists

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Linked List, Recursion
**Problem Link:** https://leetcode.com/problems/merge-two-sorted-lists/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** Iterative Merge with Dummy Head
- **Time Complexity:** `O(n + m)`
- **Space Complexity:** `O(1)`
- **Summary:** Uses a dummy head and a current pointer to iteratively link the smaller node from either list, then attaches the remaining nodes of the non-empty list.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1
        curr2 = list2
        curr3 = ListNode(0)
        head3 = curr3

        while curr1 and curr2:
            if curr1.val <= curr2.val:
                curr3.next = curr1
                curr1 = curr1.next
            else:
                curr3.next = curr2
                curr2 = curr2.next
            
            curr3 = curr3.next   # move forward

        # attach remaining
        if curr1:
            curr3.next = curr1
        else:
            curr3.next = curr2

        return head3.next
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Both input lists are already sorted, so the merged list can be built by repeatedly picking the smaller current node.
2. A dummy head node simplifies edge cases by providing a stable starting point before the actual merged list begins.
3. Traverse both lists simultaneously, appending the smaller node to the result and advancing that list's pointer.
4. Once one list is exhausted, attach the remainder of the other list directly since it is already sorted.
5. Return the node after the dummy head as the head of the merged list.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Recursive Merge
- **Time Complexity:** `O(n + m)`
- **Space Complexity:** `O(n + m)`
- **How it works:** Recursively chooses the smaller head node and links it to the result of merging the rest. It is less optimal than the iterative approach because it uses O(n + m) call stack space.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
        if list1.val <= list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Collect Values and Sort** | `O((n + m) log (n + m))` | `O(n + m)` | Extract all values from both lists into a list, sort it, then rebuild a new linked list. Simpler to implement but slower and uses extra space. |
| **Insert Each Node of List2 into List1** | `O(n * m)` | `O(1)` | For every node in list2, find its correct position in list1 and insert it. Avoids extra space but is much slower for large inputs. |

---

## 5. Key Revision Takeaways

- A dummy head node removes special-case handling for the first node of the merged list.
- Iterative merging of two sorted linked lists achieves O(n + m) time and O(1) extra space.
- After one list is exhausted, the rest of the other list can be attached in O(1) because it is already sorted.
