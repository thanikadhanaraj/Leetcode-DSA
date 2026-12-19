class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res = nums[0]
        cur_min = 1
        cur_max = 1

        for n in nums:
            temp = cur_max * n
            cur_max = max(temp, cur_min * n, n)
            cur_min = min(temp, cur_min * n, n)
            res = max(res, cur_max)

        return res
