from typing import Optional

# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return None
        
        leftmost = root
        
        # Traverse down level by level until reaching the leaf level
        while leftmost.left:
            curr = leftmost
            
            # Traverse across the current level using next pointers
            while curr:
                # 1. Connect children of the same parent
                curr.left.next = curr.right
                
                # 2. Connect right child to the next parent's left child
                if curr.next:
                    curr.right.next = curr.next.left
                
                curr = curr.next
            
            # Move down to the start of the next level
            leftmost = leftmost.left
            
        return root
