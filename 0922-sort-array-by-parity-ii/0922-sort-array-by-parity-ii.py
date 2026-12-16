
class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        a = [0] * len(nums)

        even = 0
        odd = 1

        for i in nums:
            if i % 2 == 0:
                a[even] = i
                even += 2
            else:
                a[odd] = i
                odd += 2

        return a
