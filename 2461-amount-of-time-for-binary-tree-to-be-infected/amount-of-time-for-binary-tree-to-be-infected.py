# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def amountOfTime(self, root: TreeNode | None, start: int) -> int:
        graphs = defaultdict(list)
        def build(node, parent):
            if not node: return
            if parent:
                graphs[parent.val].append(node.val)
                graphs[node.val].append(parent.val)
            build(node.left, node)
            build(node.right, node)
        build(root, None)

        visited = {start}
        q = deque([start])
        minutes = -1
        while q:
            minutes += 1
            for i in range(len(q)):
                node = q.popleft()
                for nei in graphs[node]:
                    if nei not in visited:
                        q.append(nei)
                        visited.add(nei)
        return minutes