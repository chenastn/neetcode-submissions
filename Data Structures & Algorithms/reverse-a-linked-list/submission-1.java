/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */

class Solution {
    public ListNode reverseList(ListNode head) {
        /**
        notes: initial thoughts are to recursively go through the list reversing each pointer as they pop off the call stack
        however a more optimized approach is to just iteratively reverse the pointers keeping track of the next node
        */
        ListNode prev = null;
        ListNode curr = head;

        while (curr != null) {
            ListNode t = curr.next;
            curr.next = prev;

            prev = curr;
            curr = t;
        }

        return prev;
    }
}
