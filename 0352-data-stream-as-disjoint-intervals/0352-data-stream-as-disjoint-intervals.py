from bisect import bisect_left
from typing import List

class SummaryRanges:

    def __init__(self):
        # Stores disjoint intervals as [start, end] sorted by start
        self.intervals = []

    def addNum(self, value: int) -> None:
        # Find the insertion index based on the start of the intervals
        idx = bisect_left(self.intervals, [value, value])
        
        # Check if 'value' is already covered by the interval immediately before idx
        if idx > 0 and self.intervals[idx - 1][1] >= value:
            return
        # Check if 'value' is already the start of the interval at idx
        if idx < len(self.intervals) and self.intervals[idx][0] == value:
            return
            
        # Check if 'value' bridges the previous and next intervals (e.g., [1, 2] and [4, 5] with value=3)
        merge_prev = (idx > 0 and self.intervals[idx - 1][1] + 1 == value)
        merge_next = (idx < len(self.intervals) and self.intervals[idx][0] - 1 == value)
        
        if merge_prev and merge_next:
            self.intervals[idx - 1][1] = self.intervals[idx][1]
            self.intervals.pop(idx)
        elif merge_prev:
            self.intervals[idx - 1][1] = value
        elif merge_next:
            self.intervals[idx][0] = value
        else:
            self.intervals.insert(idx, [value, value])

    def getIntervals(self) -> List[List[int]]:
        return self.intervals
