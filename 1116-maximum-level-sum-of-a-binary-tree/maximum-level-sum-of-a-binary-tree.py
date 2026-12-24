# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        level_sum = []
        def dfs(root, level):
            if not root:
                return None
            if level >= len(level_sum):
                level_sum.append(0)
            level_sum[level] += root.val
            dfs(root.left, level + 1)
            dfs(root.right, level + 1)
        dfs(root, 0)
        res = 0
        maxi = level_sum[0]
        for i in range(1, len(level_sum)):
            if level_sum[i] > maxi:
                res = i
                maxi = level_sum[i]
        return res + 1 

        