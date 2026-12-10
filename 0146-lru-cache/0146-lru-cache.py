class Node:
    __slots__ = ("val", "left", "right", "key")

    def __init__(self, key=0, val=0, left=None, right=None):
        self.key = key
        self.val = val
        self.left = left
        self.right = right

class DoubleList():
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.right = self.tail
        self.tail.left = self.head
    
    def remove(self, node: Node) -> None:
        node.left.right = node.right
        node.right.left = node.left
    
    def insert(self, node: Node) -> None:
        prev = self.tail.left
        prev.right = node
        node.left = prev
        node.right = self.tail
        self.tail.left = node

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.size = 0
        self.dll = DoubleList()
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.dll.remove(node)
        self.dll.insert(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.dll.remove(node)
            self.dll.insert(node)
            return
            
        node = Node(key, value)
        self.cache[key] = node
        self.dll.insert(node)
        
        if len(self.cache) > self.capacity:
            lru = self.dll.head.right
            self.dll.remove(lru)
            del self.cache[lru.key]
            