class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        r=-1
        for i in nums:
            if i>0 and -i in nums:
                r=max(r,i)
        return r