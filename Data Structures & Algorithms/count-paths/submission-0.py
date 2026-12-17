class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Space-optimized DP: we only need the row directly below the current row.
        # Initialize as the bottom row (row m - 1): from any cell in the bottom row, 
        # moving right is the only valid move toward the bottom-right goal,
        # so every cell in the bottom row has exactly 1 unique path.
        dp = [1] * n

        # Move upward from the second-to-last row (m - 2) to the top row (0).
        # The last column (n - 1) always has 1 path (moving straight down), 
        # so dp[n - 1] stays 1 and does not need to be recomputed.
        for i in range(m - 2, -1, -1):
            # Move right-to-left from column n - 2 down to 0 so dp[j + 1]
            # already holds the updated value for the *current* row i.
            for j in range(n - 2, -1, -1):
                # Before addition:
                #   dp[j]     = paths from (i + 1, j) [down]
                #   dp[j + 1] = paths from (i, j + 1) [right]
                # Total paths from (i, j) is the sum of moving down and right.
                dp[j] += dp[j + 1]

        # Top-left cell (0, 0) holds the total unique paths to (m - 1, n - 1).
        return dp[0]