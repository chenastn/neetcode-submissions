# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        notes:
        initial thoughts are to first reverse the linked list then iterate down from the start and simply get rid of the nth node
        or more simply we can keep two pointers, iterate down first to count the length of the list then use that length and n to find the exact node to remove

        we know that n is the distance from either end of the linked list. this gives us that we can just find the n from the start using a right pointer
        then we can keep this distance and just move our right pointer to the end. we can then simply remove the left pointer which is now the nth element
        """
        dummy = ListNode(None, head)
        left, right = dummy, head

        while n > 0 and right:
            right = right.next
            n -= 1

        while right:
            left = left.next
            right = right.next

        # delete
        left.next = left.next.next

        return dummy.next