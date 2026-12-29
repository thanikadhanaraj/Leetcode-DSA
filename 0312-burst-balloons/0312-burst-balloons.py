class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        arr = [1] + nums + [1]
        m = len(arr)
        dp = [[0] * m for _ in range(m)]

        for length in range(2, m):
            for left in range(m - length):
                right = left + length
                best = 0
                for k in range(left + 1, right):
                    coins = dp[left][k] + dp[k][right] + arr[left] * arr[k] * arr[right]
                    if coins > best:
                        best = coins
                dp[left][right] = best

        return dp[0][m - 1]
