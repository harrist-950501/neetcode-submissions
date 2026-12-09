"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # oldToNew = {None: None}

        cur = head
        while cur:
            cur.next = Node(cur.val, cur.next)
            cur = cur.next.next

        cur = head
        while cur:
            cur.next.random = cur.random.next if cur.random else None
            cur = cur.next.next

        copyHead = head.next if head else None

        cur = head
        while cur:
            nxt = cur.next.next # original next
            cur.next.next = nxt.next if nxt else None
            cur.next = nxt
            cur = cur.next

        return copyHead
        