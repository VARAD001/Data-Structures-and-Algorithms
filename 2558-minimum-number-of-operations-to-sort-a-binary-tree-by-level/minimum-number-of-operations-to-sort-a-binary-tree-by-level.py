# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minimumOperations(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        self.res = 0
        def selection_sort(level):
            n = len(level)
            sorted_level = sorted(level)
            indices = {v:i for i, v in enumerate(sorted_level)}
            visited = [False]*n
            for i in range(n):
                if visited[i] or i == indices[level[i]]:
                    visited[i] = True
                    continue
                cycle_len = 0
                j = i
                while not visited[j]:
                    visited[j] = True
                    j = indices[level[j]]
                    cycle_len += 1
                self.res += cycle_len - 1


        q = deque([root])
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            selection_sort(level)
        return self.res

    
