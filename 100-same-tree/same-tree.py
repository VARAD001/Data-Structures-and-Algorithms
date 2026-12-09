# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        stack = [(p,q)]
        while stack:
            one, two = stack.pop()
            if not one and not two:
                continue
            if not one or not two or one.val != two.val:
                return False
            stack.append((one.right, two.right))
            stack.append((one.left, two.left))
        return True

            
        