# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        notes:
        intial thoughts are to do this recursively, but this is space inefficient since we need the call stack to store nodes
        we can instead do this iteratively, just reversing the pointer at each node position

        we have to be sure to keep track of the next node before changing the current node's next value, this ensures we dont lose our list
        """
        curr = head
        reverseHead = None

        while curr:
            temp = curr.next
            curr.next = reverseHead
            reverseHead = curr
            curr = temp

        return reverseHead