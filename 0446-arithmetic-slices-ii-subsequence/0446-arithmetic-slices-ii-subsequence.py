from collections import defaultdict
from typing import List


class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [defaultdict(int) for _ in range(n)]
        ans = 0

        for i in range(n):
            for j in range(i):
                diff = nums[i] - nums[j]
                prev_count = dp[j][diff]

                # Subsequences ending at j with this diff become length >= 3 when extended by nums[i]
                ans += prev_count

                # Extend existing subsequences from j, plus add the new pair (nums[j], nums[i])
                dp[i][diff] += prev_count + 1

        return ans
