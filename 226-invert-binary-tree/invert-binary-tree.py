# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def _swap(self, node):
        temp = node.left
        node.left = node.right
        node.right = temp

    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None
        self.invertTree(root.right)
        self.invertTree(root.left)
        self._swap(root)
        return root

        