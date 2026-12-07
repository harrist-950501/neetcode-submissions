# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast.next != None and fast.next.next != None:
            slow = slow.next
            fast = fast.next.next
        backCur = slow.next
        slow.next = None
        
        prev = None
        while backCur:
            nxt = backCur.next
            backCur.next = prev
            prev = backCur
            backCur = nxt
        backHead = prev

        dummy = ListNode()
        tail = dummy
        while backHead:
            tail.next = head
            head = head.next
            tail.next.next = backHead
            backHead = backHead.next
            tail = tail.next.next
        tail.next = head
        head = dummy.next