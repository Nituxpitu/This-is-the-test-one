# 141 - Linked List Cycle

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Floyd's Cycle Finding Algorithm, Hash Table, Linked List, Two Pointers
**Problem Link:** https://leetcode.com/problems/linked-list-cycle/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Hash Table / Visited Nodes List
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(n)`
- **Summary:** The code traverses the linked list while storing visited nodes in a list. It checks membership in that list for every node to detect a repeat, which indicates a cycle.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        l=[]
        curr=head
        while curr:
            if curr not in l:
                l.append(curr)
            elif curr.next==None:
                return False
            else:
                return True
            curr=curr.next
        return False
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Observe that a cycle means some node will be visited more than once during traversal.
2. Decide to keep track of all nodes seen so far in a container.
3. Choose a Python list to store visited node references.
4. For each current node, check if it already exists in the list; if yes, a cycle is present.
5. If the end of the list is reached without repeats, there is no cycle.

---

## 3. Optimal Solution

- **Approach:** Floyd's Tortoise and Hare
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`
- **Why it is better:** Uses two pointers moving at different speeds. If there is a cycle, the fast pointer eventually meets the slow pointer. This achieves linear time and constant space, beating the user's quadratic time and linear space.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **Hash Set** | `O(n)` | `O(n)` | Store visited node references in a hash set for O(1) average lookup, giving linear time but linear space. |
| **Brute Force Pairwise Check** | `O(n^2)` | `O(1)` | For each node, traverse the rest of the list to see if it appears again; constant space but very slow. |

---

## 5. Key Revision Takeaways

- Floyd's algorithm detects cycles in O(n) time and O(1) space.
- Avoid using `in` on a list inside a loop; it makes the algorithm O(n^2).
