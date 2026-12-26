class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0:
            return 0.0
        if n == 0:
            return 1.0

        res = 1.0
        power = abs(n)

        while power > 0:
            if power & 1:
                res *= x
            x *= x
            power >>= 1
        

        return res if n > 0 else 1.0 / res
