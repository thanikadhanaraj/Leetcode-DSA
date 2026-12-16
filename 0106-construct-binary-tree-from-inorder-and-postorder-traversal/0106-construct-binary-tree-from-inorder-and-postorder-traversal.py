# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        # Map each value to its index in inorder for O(1) lookups
        inorder_idx = {val: i for i, val in enumerate(inorder)}
        
        def helper(left: int, right: int) -> Optional[TreeNode]:
            # Base case: no elements left to construct the subtree
            if left > right:
                return None
            
            # The last element in postorder is always the root of the current subtree
            root_val = postorder.pop()
            root = TreeNode(root_val)
            
            # Find the split index in inorder
            mid = inorder_idx[root_val]
            
            # Build the RIGHT subtree first because postorder pops from the end (Root -> Right -> Left)
            root.right = helper(mid + 1, right)
            root.left = helper(left, mid - 1)
            
            return root
            
        return helper(0, len(inorder) - 1)
