# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l, r = l1, l2
        dummy = ListNode()
        tail = dummy
        dOver = 0
        while l or r or dOver != 0:
            lV = l.val if l else 0
            rV = r.val if r else 0
            dSum = lV + rV + dOver
            dOver = dSum // 10
            tail.next = ListNode(dSum % 10)
            tail = tail.next
            l = l.next if l else None
            r = r.next if r else None

        return dummy.next
        