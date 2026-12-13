# Problem: 21 - Merge Two Sorted Lists
# Link: https://leetcode.com/problems/merge-two-sorted-lists/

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
        
