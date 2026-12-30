# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def insertIntoMaxTree(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # Base case: empty spot reached, or current node is smaller than val
        if not root or root.val < val:
            return TreeNode(val, left=root)
        
        # Otherwise, val belongs in the right subtree
        root.right = self.insertIntoMaxTree(root.right, val)
        return root
