# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    res = 0
    sol = None

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if root is None:
            return
        
        leftNodes = self.kthSmallest(root.left, k)
        self.res += 1
        if self.res == k:
            self.sol = root.val
            return root.val
        rightNodes = self.kthSmallest(root.right, k)
        return self.sol