# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        notes:
        initial thoughts are that we can use a set and as we iterate through the linked list add our current node's value to the set
        once we reach a duplicate element we can return true
        
        more efficiently, using less memory, we can use the tortoise & hare algorithm (slow & fast pointers)
        our fast pointer moves by 2 nodes and our slow pointer moves by 1 node. if our slow and fast pointer meet eachother we know
        a cycle must exist since if no cycle exists our slow and fast pointer will never interact
        """
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False
