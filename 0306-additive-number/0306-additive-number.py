class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)

        for i in range(1, n):
            for j in range(i + 1, n):
                if num[0] == "0" and i > 1:
                    break
                if num[i] == "0" and j > i + 1:
                    continue

                num1 = int(num[:i])
                num2 = int(num[i:j])
                k = j

                while k < n:
                    num3 = num1 + num2
                    s3 = str(num3)
                    if not num.startswith(s3, k):
                        break
                    k += len(s3)
                    num1, num2 = num2, num3

                if k == n:
                    return True

        return False
