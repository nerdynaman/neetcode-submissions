# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.checkGoodNode(root, float('-inf'))
    def checkGoodNode(self, root, highest):
        if root is None:
            return 0
        currNodeGood = 1 if root.val>=highest else 0
        return currNodeGood + self.checkGoodNode(root.left, max(highest, root.val)) + self.checkGoodNode(root.right, max(highest, root.val))