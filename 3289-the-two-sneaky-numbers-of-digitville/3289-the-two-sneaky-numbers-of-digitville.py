class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        seen = set()
        result = []

        for i in nums:
            if i in seen:
                result.append(i)
            else:
                seen.add(i)

        return result