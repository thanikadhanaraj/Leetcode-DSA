from typing import List


class Solution:

  def mergeStones(self, stones: List[int], k: int) -> int:
    n = len(stones)

    # Each merge reduces the number of piles by (k - 1).
    # To reach 1 pile from n piles, (n - 1) must be divisible by (k - 1).
    if (n - 1) % (k - 1) != 0:
      return -1

    # Build a prefix sum array for O(1) range sum queries
    prefix_sum = [0] * (n + 1)
    for i in range(n):
      prefix_sum[i + 1] = prefix_sum[i] + stones[i]

    # dp[i][j] = minimum cost to merge stones[i...j] into as few piles as possible
    dp = [[0] * n for _ in range(n)]

    # Iterate over subarray lengths starting from k
    for length in range(k, n + 1):
      for i in range(n - length + 1):
        j = i + length - 1
        dp[i][j] = float('inf')

        # Split the subarray at steps of (k - 1) so the left part always
        # reduces cleanly to 1 pile
        for mid in range(i, j, k - 1):
          dp[i][j] = min(dp[i][j], dp[i][mid] + dp[mid + 1][j])

        # If this subarray can be merged into a single pile, add the merge cost
        if (length - 1) % (k - 1) == 0:
          dp[i][j] += prefix_sum[j + 1] - prefix_sum[i]

    return dp[0][n - 1]
