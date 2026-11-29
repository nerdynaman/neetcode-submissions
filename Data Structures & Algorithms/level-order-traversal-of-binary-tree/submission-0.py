# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = [root]
        output = []
        while queue:
            output.append([node.val for node in queue])
            queueCurrLen = len(queue)
            for i in range(queueCurrLen):
                if queue[0].left:
                    queue.append(queue[0].left) 
                if queue[0].right:
                    queue.append(queue[0].right)
                queue.pop(0)
        
        return output