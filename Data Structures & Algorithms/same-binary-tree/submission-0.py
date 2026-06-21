# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        '''
        notes:
        initial thoughts are to run a dfs on both tree simultaneously,
        checking if the nodes we traverse are in the same order between the trees

        base cases:
        p and q are null == true
        p and q are not null and equal == true
        p and q are disjoint nullity == false
        p and q are not null and not equal == false
        '''
        if not p and not q:
            return True

        if not p or not q or p.val != q.val:
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)