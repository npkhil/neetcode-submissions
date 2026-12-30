# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def path(node, target):
            if not node:
                return []
            if node == target:
                return [node]
            lp = path(node.left, target)
            rp = path(node.right, target)
            if lp:
                return [node] + lp
            if rp:
                return [node] + rp
            return []

        pp = path(root, p)
        pq = path(root, q)
        i, j = 0, 0
        while i < len(pp) and j < len(pq):
            if pp[i] != pq[j]:
                return pp[i - 1]
            i += 1
            j += 1
        if j == len(pq):
            return pq[-1]
        if i == len(pp):
            return pp[-1]
        