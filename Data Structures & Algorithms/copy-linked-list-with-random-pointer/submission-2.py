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
        """
        notes:
        we have to create another identical linked list, completely separate from the original list

        deep copy characteristics:
        - contains all n nodes
        - the original value
        - the origial pointers (next and random)

        creating the original linked list with just next and val is trivial
        
        when handling random pointers, we can use a hashmap to map nodes to their random reference

        in our first pass we can iterate over the nodes adding their values to a hashmap and trivially build the deep copy of val and next
        in our second pass we can assign the random pointers looking at our hashmap for the random reference
        """
        if head is None: return None

        # 1. first we build the hashmap with all values of our linked list
        randoms = {}
        curr = head

        while curr:
            randoms[curr] = Node(curr.val) # build the new linked list
            curr = curr.next

        # 2. we can connect and assign random pointers from our hashmap
        curr = head
        deepCopyHead = randoms[head]

        while curr:
            deepCopy = randoms[curr]
            deepCopy.next = randoms.get(curr.next)
            deepCopy.random = randoms.get(curr.random)
            curr = curr.next

        return deepCopyHead