
class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        s = 0
        n = len(arr)

        for k in range(1, n+1, 2):
            for i in range(n-k+1):
                s += sum(arr[i:i+k])

        return s
