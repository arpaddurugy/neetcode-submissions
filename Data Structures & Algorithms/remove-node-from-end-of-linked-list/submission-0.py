class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #count position from the front
        cur = head
        total = 0
        while cur:
            cur = cur.next
            total += 1

        dummy = ListNode(0, head)
        cur = dummy
        num = 0
        while num < total - n:
            cur = cur.next
            num += 1

        cur.next = cur.next.next 
        return dummy.next