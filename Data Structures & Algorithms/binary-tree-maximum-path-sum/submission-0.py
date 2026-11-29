# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    maxVal = float('-inf')
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxPath(root)
        return self.maxVal
    def maxPath(self, root):
        if root is None:
            return 0
        pathValL = max(self.maxPath(root.left),0)
        pathValR = max(self.maxPath(root.right),0)

        self.maxVal = max(pathValL+pathValR+root.val, self.maxVal)

        return max(pathValL, pathValR) + root.val
        