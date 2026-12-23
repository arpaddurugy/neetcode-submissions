# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast=head, head.next
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        cur=slow.next
        slow.next=None
        prev=None
        while cur:
            nxt=cur.next
            cur.next=prev
            prev=cur
            cur=nxt
        first,second=head.next,prev
        newhead=head
        while second:
            newhead.next=second
            second=second.next
            newhead=newhead.next
            if first:
                newhead.next=first
                first=first.next
                newhead=newhead.next
