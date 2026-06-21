# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        '''
        notes:
        given that the tree is binary,
        we can recursively iterate down the tree along its deepest path,
        incrementing its depth value as we go down the tree
        '''
        if not root:
            return 0

        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))