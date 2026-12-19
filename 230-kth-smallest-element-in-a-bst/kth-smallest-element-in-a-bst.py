# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        def dfs(root, k):
            if not root:
                return [-1, k]
            left = dfs(root.left, k)
            left, k = left[0], left[1]
            if k == 0:
                return [left, k]
            k -= 1
            if k == 0:
                return [root.val, k]
            return dfs(root.right, k)
        return dfs(root, k)[0]
        
        