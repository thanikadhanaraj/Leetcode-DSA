class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        if k < 0:
            return 0

        count = 0

        if k == 0:
            for i in set(nums):
                if nums.count(i) > 1:
                    count += 1
        else:
            seen = set(nums)

            for i in seen:
                if i + k in seen:
                    count += 1

        return count