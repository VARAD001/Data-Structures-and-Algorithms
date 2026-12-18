# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        n = k
        res = root.val
        def dfs(root):
            nonlocal n, res
            if not root:
                return 
            dfs(root.left)
            if n == 0:
                return
            n -= 1
            if n == 0:
                res = root.val
                return
            dfs(root.right)
        dfs(root)
        return res
        
        