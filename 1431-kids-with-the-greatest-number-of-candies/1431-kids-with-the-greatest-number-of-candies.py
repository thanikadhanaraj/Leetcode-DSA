
class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        maxi = max(candies)
        result = []

        for i in candies:
            if i + extraCandies >= maxi:
                result.append(True)
            else:
                result.append(False)

        return result
