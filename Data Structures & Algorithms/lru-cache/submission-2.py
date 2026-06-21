class LRUCache:
    """
    notes:
    looking at the problem initially, we see that there are key value pairs. this hints towards a hashmap
    hashmaps already follow o(1) time for put and get functionality

    there must be a least recently used criteria that prioritizes the element that has been least recently used
    to be removed from the cache when using put(). this hints towards a priority queue

    key ideas of the structure:
    - we must keep track of the capacity
    - we must keep a doubly linked list
    - we must keep a hashmap, which is tracks the input as a key and the value as a pointer to the nodes of the dll
        --> nodes look like {key, val} with prev and next
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.l, self.r = Node(0, 0), Node(0, 0)
        self.l.next, self.r.prev = self.r, self.l # l = lru, r = mru

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].v
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            # remove from list and delete the lru from the cache
            lru = self.l.next
            self.remove(lru)
            del self.cache[lru.k]
    
    def remove(self, node):
        prev, next = node.prev, node.next
        prev.next, next.prev = next, prev

    def insert(self, node):
        prev, next = self.r.prev, self.r
        prev.next = next.prev = node
        node.next, node.prev = next, prev
        
class Node:
    def __init__(self, k, v):
        self.k, self.v = k, v
        self.prev = self.next = None