from typing import List

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        
        while left < right:
            mid = (left + right) // 2
            
            # If the slope is falling, a peak must exist on the left (including mid)
            if nums[mid] > nums[mid + 1]:
                right = mid
            # If the slope is rising, a peak must exist on the right
            else:
                left = mid + 1
                
        return left
