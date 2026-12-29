class ListNode:
    def __init__(self, key=0, val=0, prev = None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = None
        self.tail = None

    #helpers
    def insert(self, key, val):
        cpy = self.head
        self.head = ListNode(key, val,None,cpy)
        if cpy: cpy.prev = self.head
        else:
            self.tail = self.head

    def remove(self, node):
        prv, nxt = node.prev, node.next
        if prv: 
            prv.next = nxt
            if self.tail == node: self.tail = prv
        if nxt: 
            nxt.prev = prv
            if self.head == node: self.head = nxt
        if not prv and not nxt:
            self.tail, self.head = None, None
        self.cache.pop(node.key)

    def get(self, key: int) -> int:
        if key in self.cache.keys():
            value = self.cache[key].val
            self.remove(self.cache[key])
            self.insert(key, value)
            self.cache[key] = self.head 
            return value
        return -1       

    def put(self, key: int, value: int) -> None:
        if key not in self.cache.keys():
            if len(self.cache) + 1 > self.capacity:
                self.remove(self.tail)
        else:
            self.remove(self.cache[key])
        self.insert(key,value)
        self.cache[key] = self.head

            
