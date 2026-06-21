/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    public List<Integer> rightSideView(TreeNode root) {
        /**
        notes:
        initial thoughts are to run a level order traversal, then taking the last node and adding it to the return list
        */
        List<Integer> r = new ArrayList<>();
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);

        while (!q.isEmpty()) {
            TreeNode right = null;
            int qSize = q.size();
            
            for (int i = 0; i < qSize; i++) {
                TreeNode curr = q.poll();

                if (curr != null) {
                    right = curr;
                    q.offer(curr.left);
                    q.offer(curr.right);
                }
            }
            if (right != null) {
                r.add(right.val);
            }
        }

        return r;
    }
}
