class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # Find the largest start coordinate so we can size a coordinate-indexed array up to it
        max_val = max(interval[0] for interval in intervals)

        # mp[pos] stores (farthest_end + 1) among intervals starting at `pos`;
        # using +1 lets 0 represent "no interval starts at `pos`" (since ends can be >= 0)
        mp = [0] * (max_val + 1)
        for start, end in intervals:
            mp[start] = max(end + 1, mp[start])

        res = []
        have = -1            # Current farthest end reached in the active merged interval
        interval_start = -1  # Start coordinate of the active merged interval (-1 = none active)

        # Sweep left-to-right across all positions up to max_val
        for i in range(len(mp)):
            if mp[i] != 0:
                # Start a new merged interval if one isn't already open
                if interval_start == -1:
                    interval_start = i
                # Extend the active merged interval's end if an interval starting at `i` reaches further
                have = max(mp[i] - 1, have)

            # If we've reached `have` and no interval starting at `i` pushed `have` past `i`,
            # the current merged interval cannot extend any further (note: if mp[i] extended `have`
            # to `i`, `have == i` is still true and closes a single-point interval [i, i])
            if have == i:
                res.append([interval_start, have])
                have = -1
                interval_start = -1

        # Flush any open interval that extends past `max_val` (the end of `mp`)
        if interval_start != -1:
            res.append([interval_start, have])

        return res