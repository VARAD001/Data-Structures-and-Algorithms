# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sameTree(self, p, q):
        if not p and not q:
            return True
        if not q or not p or p.val != q.val:
            return False
        return self.sameTree(p.left, q.left) and self. sameTree(p.right, q.right)
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        stack = [root]
        while stack:
            node = stack.pop()
            if self.sameTree(node, subRoot):
                return True
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return False
