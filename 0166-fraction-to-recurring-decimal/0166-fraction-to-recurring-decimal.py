class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"
        out = ["-"] if (numerator < 0) ^ (denominator < 0) else []
        a, b = abs(numerator), abs(denominator)
        out.append(str(a // b))
        rem = a % b
        if rem == 0:
            return "".join(out)
        out.append(".")
        pos = {}
        while rem:
            if rem in pos:
                out.insert(pos[rem], "(")
                out.append(")")
                break
            pos[rem] = len(out)
            rem *= 10
            out.append(str(rem // b))
            rem %= b
        return "".join(out)
