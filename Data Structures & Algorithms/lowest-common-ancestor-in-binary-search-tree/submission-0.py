# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        notes:
        initial thoughts are that, given this is a bst, we can use the intuition of a binary search
        by comparing our p, q, and root to see which side of the tree we should explore

        we can keep doing this with moving our root down the tree iteratively. this allows us to continually split the tree
        similar to a binary search

        this gives us three cases for each iteration step:
        1. if p.val and q.val are both less than root.val then we move root left
        2. if p.val and q.val are both greater than root.val then we move root right
        3. if p.val and q.val are less than and greater than root.val, respectively, then root must be lca
        """
        curr = root

        while curr:
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            else:
                return curr
