# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """
        notes:
        we can iterate down both linked-lists simultaneously checking current values
        after comparing these values we add them to the return list
        """
        if not list1:
            return list2
        if not list2:
            return list1

        dummy = ListNode()  # Dummy node to simplify edge cases
        tail = dummy        # Tail pointer to build the merged list
        
        # Traverse both lists, always attaching the smaller node
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        
        # Attach the remaining nodes (if any)
        tail.next = list1 if list1 else list2
        
        return dummy.next  # The merged list starts after the dummy node