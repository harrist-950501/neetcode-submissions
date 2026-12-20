class Node:
    def __init__(self, key, val, prev=None, nxt=None):
        self.prev = prev
        self.nxt = nxt
        self.key = key
        self.val = val
        
class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.keyToNode = {}
        self.start = Node(-1, 0)
        self.end = Node(-1, 0)
        self.start.nxt = self.end
        self.end.prev = self.start

    def get(self, key: int) -> int:
        if key in self.keyToNode:
            node = self.keyToNode.get(key)
            self._remove(node)
            self._insert(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.keyToNode:
            node = self.keyToNode.get(key)
            node.val = value
            self._remove(node)
            self._insert(node)
        else:
            node = self.keyToNode[key] = Node(key, value)
            self._insert(node)
            if len(self.keyToNode) > self.capacity:
                del self.keyToNode[self.start.nxt.key]
                self._remove(self.start.nxt)

    def _remove(self, node):
        before = node.prev
        before.nxt = before.nxt.nxt
        before.nxt.prev = before

    def _insert(self, node):
        temp = self.end.prev
        temp.nxt = node
        node.prev = temp
        node.nxt = self.end
        self.end.prev = node
        
