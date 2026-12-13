# Problem: 19 - Remove Nth Node From End of List
# Link: https://leetcode.com/problems/remove-nth-node-from-end-of-list/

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
        
