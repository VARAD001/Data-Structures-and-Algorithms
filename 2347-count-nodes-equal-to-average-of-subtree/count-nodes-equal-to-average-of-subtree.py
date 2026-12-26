# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        stack = [(root, False)]
        stats = {}
        res = 0
        while stack:
            node, visited = stack.pop()
            if not node:
                continue
            if not visited:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))
            else:
                ls, lc = stats.get(node.left, (0, 0))
                rs, rc = stats.get(node.right, (0, 0))
                total_sum = ls + rs + node.val
                total_count = lc + rc + 1
                stats[node] = (total_sum, total_count)
                if total_sum//total_count == node.val:
                    res += 1
        return res



