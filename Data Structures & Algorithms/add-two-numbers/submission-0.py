# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        '''
        notes:
        since the numbers are stored in reverse order we can simply iterate down the list
        keeping track of carry over values and populating new nodes with carry in values
        '''
        dummy = ListNode(0)
        c = dummy
        carry = 0
        curr1, curr2 = l1, l2

        while curr1 or curr2 or carry:
            val1 = curr1.val if curr1 else 0
            val2 = curr2.val if curr2 else 0

            total = val1 + val2 + carry
            carry = total // 10
            c.next = ListNode(total % 10)

            c = c.next
            curr1 = curr1.next if curr1 else None
            curr2 = curr2.next if curr2 else None

        return dummy.next

            
