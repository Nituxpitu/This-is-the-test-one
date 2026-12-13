# Problem: 141 - Linked List Cycle
# Link: https://leetcode.com/problems/linked-list-cycle/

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
        
