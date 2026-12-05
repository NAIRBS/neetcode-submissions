class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort() # Greedy approach
        result = 0
        prevEnd = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prevEnd: # If no overlap, replace with new end time
                prevEnd = end
            else:
                result += 1
                prevEnd = min(end, prevEnd) # Overlap found so fix the gap
        return result