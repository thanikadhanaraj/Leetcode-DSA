from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Count the frequency of each character
        counts = sorted(Counter(s).values())
        
        # If distinct characters are already <= k, no deletions needed
        if len(counts) <= k:
            return 0
            
        # Sum the smallest frequencies to leave only the k most frequent characters
        return sum(counts[:-k])
