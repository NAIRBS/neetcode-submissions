class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Ensure text1 is the longer string so the 1D DP array uses O(min(m, n)) space.
        if len(text1) < len(text2):
            text1, text2 = text2, text1

        # dp[j] holds the LCS length for text1[i:] and text2[j:] from the previous row (i + 1).
        # Extra trailing 0 at index len(text2) acts as the base case for out-of-bounds j + 1.
        dp = [0] * (len(text2) + 1)

        # Iterate backwards over text1 from the end down to index 0.
        for i in range(len(text1) - 1, -1, -1):
            # prev tracks dp[i + 1][j + 1] (the diagonal value from the prior row/column).
            prev = 0

            # Iterate backwards over text2 so updating dp[j] does not overwrite values needed yet.
            for j in range(len(text2) - 1, -1, -1):
                # Save current dp[j] (which is dp[i + 1][j]) before overwriting it for row i.
                temp = dp[j]

                if text1[i] == text2[j]:
                    # Characters match: include this character (1) + LCS of remaining suffixes (prev).
                    dp[j] = 1 + prev
                else:
                    # Characters differ: take best of skipping text1[i] (dp[j]) or text2[j] (dp[j + 1]).
                    dp[j] = max(dp[j], dp[j + 1])

                # Shift prev left for the next iteration (j - 1), becoming the new diagonal value.
                prev = temp

        # dp[0] now holds the LCS length for the full strings text1[0:] and text2[0:].
        return dp[0]