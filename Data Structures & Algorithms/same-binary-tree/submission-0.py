# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.status=True
        def same(node1, node2):
            if node1 is None and node2 is None:
                return
            if not node1 or not node2:      
                self.status = False
                return
            if node1.val!=node2.val:
                self.status=False
                return
            same(node1.left, node2.left)
            same(node1.right, node2.right)
        same(p, q)
        return self.status