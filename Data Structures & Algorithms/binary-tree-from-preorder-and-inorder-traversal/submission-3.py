# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pos = {value: i for i, value in enumerate(inorder)}
        return self.build(preorder, 0, len(preorder)-1, inorder, 0, len(inorder)-1, pos)

    def build(self, preorder, low1, high1, inorder, low2, high2, pos):

        if low1>high1 or low2>high2:
            return None

        currRoot = preorder[low1]
        currIdx = pos[currRoot]
        leftTreeSize = currIdx - low2
        
        root = TreeNode(currRoot)
        root.left = self.build(preorder, low1+1, low1+leftTreeSize, inorder, low2, currIdx-1, pos)
        root.right = self.build(preorder, low1+leftTreeSize+1, high1, inorder, currIdx+1, high2, pos)

        return root