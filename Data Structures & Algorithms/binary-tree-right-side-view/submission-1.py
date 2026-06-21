# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """
        notes:
        initial thoughts are to run a dfs down the right nodes (given that we have binary tree) until we reach a leaf node
        we can treat this like a linked-list traversal
        --> this misses the case where we have trees as shown below

            X
           / \
          O   X
         / \       
        O   X

        here we see that these X nodes should all be in the list but the dfs approach only includes the root and internal X node

        switching our approach we can use a bfs which will append the rightmost element at each depth of the tree, we can then simply return this list
        """
        r = []
        q = deque([root])

        while q:
            visible = None

            for i in range(len(q)):
                curr = q.popleft()
                if curr:
                    visible = curr
                    q.append(curr.left)
                    q.append(curr.right)
            if visible:
                r.append(visible.val)

        return r