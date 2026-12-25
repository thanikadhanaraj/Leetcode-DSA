from bisect import bisect_left
from typing import List


class Solution:

  def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
    # Sort by width ascending; for equal widths, sort by height descending
    # so envelopes with the same width cannot be nested inside each other.
    envelopes.sort(key=lambda x: (x[0], -x[1]))

    # Find the Longest Increasing Subsequence (LIS) on heights
    tails = []
    for _, h in envelopes:
      idx = bisect_left(tails, h)
      if idx == len(tails):
        tails.append(h)
      else:
        tails[idx] = h

    return len(tails)
