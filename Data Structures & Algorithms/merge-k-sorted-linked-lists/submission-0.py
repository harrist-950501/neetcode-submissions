# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        h = []
        for i, first in enumerate(lists):
            if first:
                heapq.heappush(h, (first.val, i, first))
        
        while h:
            val, i, node = heapq.heappop(h)
            tail.next = node
            if node.next:
                nxt = node.next
                heapq.heappush(h, (nxt.val, i, nxt))
            tail = tail.next
            node.next = None

        return dummy.next

        