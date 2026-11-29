# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None and subRoot is None:
            return True
        if subRoot is None and root :
            return True
        if root is None and subRoot:
            return False
        
        return True if self.match(root, subRoot) else self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def match(self, p, q):
        if p is None and q is None:
            return True
        
        if p is None or q is None or p.val != q.val:
            return False
        
        return self.match(p.left,q.left) and self.match(p.right, q.right)
