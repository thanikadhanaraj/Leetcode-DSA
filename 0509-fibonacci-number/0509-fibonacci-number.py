class Solution:
    def fib(self, n: int) -> int:
        if n==0 or n==1:
            return n
        p1=1
        p2=0
        for _ in range(2,n+1):
            curr=p1+p2
            p2,p1=p1,curr
        return p1
        