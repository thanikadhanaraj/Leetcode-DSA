class Solution:
    def maxDepth(self, s: str) -> int:
        depth=0
        depest=0
        for i in s:
            if i=="(":
                depth+=1
                depest=max(depth,depest)
            elif i==")":
                depth-=1
        return depest
        