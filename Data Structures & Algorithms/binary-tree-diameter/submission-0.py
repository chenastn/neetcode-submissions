# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        """
        notes:
        initial thoughts are to use a dfs to calculate the heights of each node,
        we can then find the maximum diameter at that node
        by storing the maximum value between the result and the left and right heights
        """
        res = 0

        def dfs(curr):
            if not curr:
                return 0
            
            l = dfs(curr.left)
            r = dfs(curr.right)

            nonlocal res

            res = max(res, l + r)
            return 1 + max(l, r)

        dfs(root)
        return res