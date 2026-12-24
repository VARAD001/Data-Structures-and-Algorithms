# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def createBinaryTree(self, descriptions: list[list[int]]) -> TreeNode | None:
        may_lekra = defaultdict(lambda : [None, None])
        # may = set()
        lekra = set()
        for i in descriptions:
            # may.add(i[0])
            lekra.add(i[1])
            if i[2]:
                may_lekra[i[0]][0] = i[1]
            else:
                may_lekra[i[0]][1] = i[1]
        
        root_val = None
        for may in may_lekra:
            if may not in lekra:
                root_val = may
        root = TreeNode(root_val)
        q = deque([root])
        while q:
            node = q.popleft()
            left, right = may_lekra[node.val]
            if left is not None:
                node.left= TreeNode(left)
            if right is not None:
                node.right = TreeNode(right)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        return root
        