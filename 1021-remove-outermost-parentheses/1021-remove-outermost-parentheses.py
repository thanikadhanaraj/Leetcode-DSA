class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        res=""
        depth=0
        for i in range(len(s)):
            if s[i]=="(":
                if depth>0:
                    res=res+s[i]
                depth+=1
            else:
                depth-=1
                if depth>0:
                    res=res+s[i]
        return res
        
        