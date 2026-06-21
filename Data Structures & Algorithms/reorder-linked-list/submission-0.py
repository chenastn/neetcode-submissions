# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        notes:
        we can break this problem down into three parts:

        1. we must break the list in half so that we can reverse the second half of the list
        we can do this using a fast and slow pointer, we increase the fast pointer by 2 and the slow pointer by 1
        this gives us the slow pointer as the partition between the first and second half of the lists

        2. we then reverse the second half of the linked list

        3. we then iterate down both linked lists adding elements from both lists in alternating order
        """
        # find middle partition
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        last_half = slow.next
        prev = slow.next = None

        while last_half: # reverse the last_half of the list
            temp = last_half.next
            last_half.next = prev
            prev = last_half
            last_half = temp

        # merge halves
        first, last_half = head, prev

        while last_half:
            temp1, temp2 = first.next, last_half.next
            first.next = last_half
            last_half.next = temp1
            first, last_half = temp1, temp2
            
