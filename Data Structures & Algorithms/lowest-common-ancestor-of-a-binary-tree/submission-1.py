# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def lca(node):
            if node is None or node is p or node is q:
                return node
            left = lca(node.left)
            right = lca(node.right)
            if left and right:
                return node             # p on one side, q on the other
            return left or right        # pass up what was found
        return lca(root)