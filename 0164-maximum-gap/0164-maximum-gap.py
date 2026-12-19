class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return 0
        
        min_val, max_val = min(nums), max(nums)
        if min_val == max_val:
            return 0
        
        n = len(nums)
        # Minimum possible maximum gap
        bucket_size = max(1, (max_val - min_val) // (n - 1))
        bucket_count = (max_val - min_val) // bucket_size + 1
        
        # Store [min, max] for each bucket
        buckets = [[float('inf'), float('-inf')] for _ in range(bucket_count)]
        
        for num in nums:
            idx = (num - min_val) // bucket_size
            buckets[idx][0] = min(buckets[idx][0], num)
            buckets[idx][1] = max(buckets[idx][1], num)
            
        max_gap = 0
        prev_max = min_val
        
        for b_min, b_max in buckets:
            # Skip empty buckets
            if b_min == float('inf'):
                continue
            max_gap = max(max_gap, b_min - prev_max)
            prev_max = b_max
            
        return max_gap
