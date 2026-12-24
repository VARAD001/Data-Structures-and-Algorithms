# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def createBinaryTree(self, descriptions: list[list[int]]) -> TreeNode | None:
        nodes = [None]*100001
        for parent, child, isleft in descriptions:
            nodes[child] = TreeNode(child)
        for parent, child, isleft in descriptions:
            if not nodes[parent]:
                root = nodes[parent] = TreeNode(parent)
            if isleft:
                nodes[parent].left = nodes[child]
            else:
                nodes[parent].right = nodes[child]
        return root