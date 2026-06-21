# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        node_values = []
        self.inOrder(root, node_values)  # Need 'self.' prefix
        
        # Check if strictly increasing
        for i in range(1, len(node_values)):  # Start from index 1
            if node_values[i] <= node_values[i-1]:  # Not strictly increasing
                return False
        return True

    def inOrder(self, node, values):  # Add 'self' parameter, remove type hints here
        if node is None:  # Capital 'N' in None
            return
        self.inOrder(node.left, values)   # Add 'self.' and 'values' parameter
        values.append(node.val)           # Use 'append' not 'add'
        self.inOrder(node.right, values)  # Add 'self.' and 'values' parameter