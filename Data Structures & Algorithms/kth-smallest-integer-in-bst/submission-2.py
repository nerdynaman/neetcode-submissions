# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    res = 0

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if root is None:
            return None
        
        leftNodes = self.kthSmallest(root.left, k)
        if leftNodes is not None:
            return leftNodes
        self.res += 1
        if self.res == k:
            return root.val
        rightNodes = self.kthSmallest(root.right, k)
        if rightNodes is not None:
            return rightNodes


