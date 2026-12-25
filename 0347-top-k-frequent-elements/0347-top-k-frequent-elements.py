from collections import Counter
from typing import List


class Solution:

  def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    # 1. Count the frequency of each number: O(n)
    count = Counter(nums)

    # 2. Create buckets where index = frequency: O(n)
    # Max possible frequency is len(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, freq in count.items():
      buckets[freq].append(num)

    # 3. Collect the top k elements from highest frequency to lowest: O(n)
    result = []
    for freq in range(len(buckets) - 1, 0, -1):
      for num in buckets[freq]:
        result.append(num)
        if len(result) == k:
          return result

    return result
