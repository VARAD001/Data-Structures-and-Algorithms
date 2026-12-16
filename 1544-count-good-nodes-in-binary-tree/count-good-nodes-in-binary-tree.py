# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        def dfs(node, lar):
            nonlocal res
            if not node: 
                return None
            if node.val >= lar:
                res += 1
            dfs(node.left, max(lar, node.val))
            dfs(node.right, max(lar, node.val))
        dfs(root, root.val)
        return res

        