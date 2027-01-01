# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxProduct(self, root: TreeNode | None) -> int:
        def get_sum(root):
            if not root:
                return 0
            return root.val + get_sum(root.left) + get_sum(root.right)
        total = get_sum(root)
        self.res = 0
        def dfs(root):
            if not root:
                return 0
            current = root.val + dfs(root.left) + dfs(root.right)
            self.res = max(self.res, current*(total - current))
            return current
        dfs(root)
        return (self.res)%(7 + (10**9))
        