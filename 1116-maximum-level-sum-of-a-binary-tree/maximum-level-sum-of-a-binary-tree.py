# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        maxi = -float('inf')
        q = deque([root])
        level = 1
        res = 1
        while q:
            summ = 0
            for i in range(len(q)):
                node = q.popleft()
                summ += node.val
                print
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if summ > maxi:
                res = level
                maxi = summ
            level += 1
        return res

        