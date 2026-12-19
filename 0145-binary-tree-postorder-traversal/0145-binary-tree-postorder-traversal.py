class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        out, st = [], [root]
        while st:
            curr = st.pop()
            out.append(curr.val)
            st.extend(c for c in (curr.left, curr.right) if c)
        return out[::-1]
