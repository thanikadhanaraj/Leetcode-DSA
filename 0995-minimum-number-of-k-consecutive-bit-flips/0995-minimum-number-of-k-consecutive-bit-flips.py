from typing import List


class Solution:

    def minKBitFlips(self, nums: List[int], k: int) -> int:
        n = len(nums)
        active_flips = 0
        total_flips = 0

        for i in range(n):
            # If the window has moved past a flip that started at i - k, remove its effect
            if i >= k and nums[i - k] == 2:
                active_flips -= 1

            # Check if the current bit effectively equals 0:
            # - nums[i] is 0 and flipped an even number of times
            # - nums[i] is 1 and flipped an odd number of times
            if active_flips % 2 == nums[i]:
                # If a k-length flip goes out of bounds, it's impossible
                if i + k > n:
                    return -1

                # Mark index i as the start of a flip using '2'
                nums[i] = 2
                active_flips += 1
                total_flips += 1

        return total_flips
