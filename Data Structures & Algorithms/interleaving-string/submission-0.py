class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False  # Length mismatch means impossible

        # Keep shorter string as s2 to minimize DP array size to O(min(m, n))
        if m < n:
            s1, s2 = s2, s1
            m, n = n, m

        # dp[j] tracks if s1[i:] + s2[j:] can form s3[i+j:] for current row i
        dp = [False for _ in range(n + 1)]
        dp[n] = True  # Base case: empty suffixes match

        for i in range(m, -1, -1):
            nextDp = True if i == m else False  # Tracks dp[j + 1] in current row
            for j in range(n, -1, -1):
                res = False if j < n else nextDp

                # Match s1[i] and use result from row below (i + 1, j)
                if i < m and s1[i] == s3[i + j] and dp[j]:
                    res = True
                # Match s2[j] and use result from right cell (i, j + 1)
                if j < n and s2[j] == s3[i + j] and nextDp:
                    res = True

                dp[j] = res
                nextDp = dp[j]  # Shift right-neighbor tracker left for next j

        return dp[0]  # Result for full strings starting at (0, 0)