# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        
        def dfs(root, p, q):
            if not root:
                return None
            if root.val == p.val:
                return p
            if root.val == q.val:
                return q
            
            left = dfs(root.left, p ,q)
            right = dfs(root.right, p, q)
            if left and right:
                return root
            if left and not right:
                return left
            if right and not left:
                return right
        return dfs(root, p, q)