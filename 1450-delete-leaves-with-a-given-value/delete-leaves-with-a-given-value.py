# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: TreeNode | None, target: int) -> TreeNode | None:
        stack = []
        visited = None
        current = root
        while stack or current:
            while current:
                stack.append(current)
                current = current.left
            current = stack[-1]
            if current.right and current.right != visited:
                current = current.right
                continue
            stack.pop()
            if not (current.left or current.right) and current.val == target:
                if not stack:
                    return None
                parent = stack[-1]
                if parent.left == current:
                    parent.left = None
                if parent.right == current:
                    parent.right = None
            else:
                visited = current
            current = None
        return root