from collections import Counter
from math import isqrt

class Solution:
    def numSquarefulPerms(self, nums: list[int]) -> int:
        n = len(nums)
        freq = Counter(nums)

        # Build valid adjacency graph: x can precede y if x + y is a perfect square
        adj = {x: set() for x in freq}
        for x in freq:
            for y in freq:
                s = x + y
                r = isqrt(s)
                if r * r == s:
                    adj[x].add(y)

        def dfs(curr: int, remaining: int) -> int:
            if remaining == 0:
                return 1
            total = 0
            for nxt in adj[curr]:
                if freq[nxt] > 0:
                    freq[nxt] -= 1
                    total += dfs(nxt, remaining - 1)
                    freq[nxt] += 1
            return total

        ans = 0
        for start in list(freq.keys()):
            freq[start] -= 1
            ans += dfs(start, n - 1)
            freq[start] += 1
        return ans
