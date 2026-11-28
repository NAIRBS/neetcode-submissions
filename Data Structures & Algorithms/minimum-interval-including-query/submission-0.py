class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort() # Sort by start time (left endpoint), to sweep them in order
        minHeap = [] # Minheap for (interval_length, right_endpoint) for intervals that have started
        res = {} # Map each query value to its minimum valid interval length
        i = 0 # Pointer tracking the next interval to consider from the sorted intervals list
        # Process queries in ascending order so intervals only need to be added and popped once
        for q in sorted(queries): 
            # Push all intervals whose start time is at or before the current query q
            while i < len(intervals) and intervals[i][0] <= q: 
                l, r = intervals[i]
                # Store length first so the heap prioritizes the smallest interval
                heapq.heappush(minHeap, (r - l + 1, r)) 
                i += 1
            # Remove intervals that ended before q (their right endpoint is less than q)
            while minHeap and minHeap[0][1] < q:
                heapq.heappop(minHeap)
            # The top of the heap is the smallest active interval covering q, or -1 if none exist
            res[q] = minHeap[0][0] if minHeap else -1
        # Return answers in the original order of queries
        return [res[q] for q in queries]