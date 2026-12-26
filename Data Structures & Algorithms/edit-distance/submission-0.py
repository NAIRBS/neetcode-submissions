class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Space-optimized bottom-up DP for edit distance; keep word2 shorter.
        m, n = len(word1), len(word2)
        if m < n:
            m, n = n, m
            word1, word2 = word2, word1

        # Base case: cost to delete remaining suffix word2[j:] (index j..n).
        dp = [n - j for j in range(n + 1)]

        for i in range(m - 1, -1, -1):
            # nextDp holds diagonal dp[i + 1][j + 1]; dp[n] is suffix cost for word1[i:].
            nextDp = dp[n]
            dp[n] = m - i

            for j in range(n - 1, -1, -1):
                temp = dp[j]  # Old dp[i + 1][j] becomes nextDp for j - 1.
                if word1[i] == word2[j]:
                    dp[j] = nextDp  # Match: diagonal transition.
                else:
                    # Delete (dp[j]), insert (dp[j + 1]), or replace (nextDp).
                    dp[j] = 1 + min(dp[j], dp[j + 1], nextDp)
                nextDp = temp

        return dp[0]
