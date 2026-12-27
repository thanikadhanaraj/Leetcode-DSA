class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        f=[]
        for i in range(1,n+1):
            f.append(i)
        I=0
        while len(f)>1:
            I=(I+k-1)%len(f)
            f.pop(I)
        return f[0]
        
        