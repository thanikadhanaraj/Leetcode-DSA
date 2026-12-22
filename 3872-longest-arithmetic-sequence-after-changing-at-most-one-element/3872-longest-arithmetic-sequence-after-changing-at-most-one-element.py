class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        size = len(nums)
        if size <= 3:
            return size

        pre = [1] * size
        pre[1] = 2
        for idx in range(2, size):
            if nums[idx] - nums[idx - 1] == nums[idx - 1] - nums[idx - 2]:
                pre[idx] = pre[idx - 1] + 1
            else:
                pre[idx] = 2

        suf = [1] * size
        suf[-2] = 2
        for idx in range(size - 3, -1, -1):
            if nums[idx + 1] - nums[idx] == nums[idx + 2] - nums[idx + 1]:
                suf[idx] = suf[idx + 1] + 1
            else:
                suf[idx] = 2

        best = max(pre)
        for idx in range(size):
            if idx > 0:
                best = max(best, pre[idx - 1] + 1)
            if idx + 1 < size:
                best = max(best, suf[idx + 1] + 1)
            if 0 < idx < size - 1:
                gap = nums[idx + 1] - nums[idx - 1]
                if gap % 2 == 0:
                    step = gap // 2
                    left_run = pre[idx - 1] if idx >= 2 and nums[idx - 1] - nums[idx - 2] == step else 1
                    right_run = suf[idx + 1] if idx + 2 < size and nums[idx + 2] - nums[idx + 1] == step else 1
                    best = max(best, left_run + 1 + right_run)
        return best
