class Solution:
    def distinctAverages(self, nums: List[int]) -> int:
        averages = set()

        nums.sort()

        while len(nums) > 0:
            small = nums.pop(0)
            large = nums.pop()

            avg = (small + large) / 2

            averages.add(avg)

        return len(averages)