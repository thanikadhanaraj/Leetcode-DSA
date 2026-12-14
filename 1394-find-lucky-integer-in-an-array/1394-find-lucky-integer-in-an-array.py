class Solution:
    def findLucky(self, arr: List[int]) -> int:
        lucky = -1

        for i in set(arr):
            if arr.count(i) == i:
                lucky = max(lucky, i)

        return lucky