import math
from typing import List


class Solution:

  def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
    m, n = len(dungeon), len(dungeon[0])

    # dp[j] tracks the minimum health needed entering column j of the current row
    dp = [math.inf] * (n + 1)
    # Base case: the knight needs at least 1 HP after rescuing the princess
    dp[n - 1] = 1

    for i in range(m - 1, -1, -1):
      for j in range(n - 1, -1, -1):
        # Minimum health needed to survive the next optimal step (down or right)
        min_next_hp = min(dp[j], dp[j + 1])

        # Health needed upon entering cell (i, j) must stay at least 1
        dp[j] = max(1, min_next_hp - dungeon[i][j])

    return dp[0]
