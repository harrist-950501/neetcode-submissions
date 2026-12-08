# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        front, back = dummy, dummy
        i = 0
        while i < n:
            back = back.next
            i += 1
        
        while back.next:
            front = front.next
            back = back.next
        
        front.next = front.next.next
        return dummy.next
        