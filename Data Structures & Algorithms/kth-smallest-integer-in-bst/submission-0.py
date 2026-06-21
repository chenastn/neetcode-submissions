# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        """
        notes:
        we can use a recursive dfs approach to count up to the kth node while popping our recursive stack
        """
        count = k
        res = root.val

        def dfs(node):
            nonlocal count, res
            if not node:
                return

            dfs(node.left)
            
            count -= 1
            if count == 0:
                res = node.val
                return res

            dfs(node.right)

        dfs(root)

        return res