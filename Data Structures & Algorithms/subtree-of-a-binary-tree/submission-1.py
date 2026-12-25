# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.found=False
        self.match=False
        def second(node1, node2):
            if not self.match:
                return
            if node1 is None and node2 is None:
                return 
            if node1 is None or node2 is None:
                self.match=False
                return
            if node1.val != node2.val:
                self.match=False
                return
            second(node1.left, node2.left)
            second(node1.right, node2.right)
                
            
        def first(node1):
            if node1 is None:
                return 
            if node1.val == subRoot.val:
                self.match=True
                second(node1, subRoot)
            if self.match:
                self.found=True
                return
            first(node1.left)
            first(node1.right)
        first(root)
        return self.found
            