# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        res = []
        def traverse(current):
            res.append(current.val)
            if current.left:
                traverse(current.left)
            if current.right:
                traverse(current.right)
        if root:
            traverse(root)
        return res