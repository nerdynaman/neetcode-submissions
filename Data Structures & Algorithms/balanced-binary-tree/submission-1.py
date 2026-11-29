# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return True if self.height(root)>=0 else False
        
    def height(self, root):
        if root is None:
            return 0
        hL, hR = self.height(root.left), self.height(root.right)
        if hL>=0 and hR>=0 and abs(hL-hR) < 2:
            return 1 + max(self.height(root.left), self.height(root.right))
        else:
            return -1