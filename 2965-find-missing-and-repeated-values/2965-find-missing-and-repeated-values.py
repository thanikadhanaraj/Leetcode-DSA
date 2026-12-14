class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        nums = []

        for row in grid:
            for i in row:
                nums.append(i)

        seen = set()
        a = 0
        b = 0

        for i in nums:
            if i in seen:
                a = i
            else:
                seen.add(i)

        for i in range(1, len(nums) + 1):
            if i not in seen:
                b = i

        return [a, b]