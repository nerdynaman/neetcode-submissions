# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    encoding = ""
    def serialize(self, root: Optional[TreeNode]) -> str:
        def encode(root):
            if root is None:
                self.encoding += '#,'
                return
            self.encoding += str(root.val) + ','
            encode(root.left)
            encode(root.right)

        self.encoding = ""
        encode(root)
        return self.encoding


        
    # Decodes your encoded data to tree.
    dataIdx = 0
    data = ''
    def deserialize(self, data: str) -> Optional[TreeNode]:
        self.data = data.split(',')

        def decode():
            if self.data[self.dataIdx] == '#':
                self.dataIdx += 1
                return None
            
            node = TreeNode(int(self.data[self.dataIdx]))
            self.dataIdx += 1

            node.left = decode()
            node.right = decode()
            return node
            
        self.dataIdx = 0
        return decode()
        