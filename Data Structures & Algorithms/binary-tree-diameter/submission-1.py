# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    maxDia = 0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameterOfBinaryTree2(root)
        return self.maxDia 

    def diameterOfBinaryTree2(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        
        hL, hR = self.diameterOfBinaryTree2(root.left), self.diameterOfBinaryTree2(root.right)
        self.maxDia = max((hL+ hR), self.maxDia)
        return 1 + max(hL, hR)