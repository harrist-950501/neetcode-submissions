# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        backHead = slow.next
        slow.next = None
        
        prev = None
        while backHead:
            nxt = backHead.next
            backHead.next = prev
            prev = backHead
            backHead = nxt
        backCur = prev

        cur = head
        while backCur:
            nxt = cur.next
            cur.next = backCur
            backCur = backCur.next
            cur.next.next = nxt
            cur = cur.next.next
            

