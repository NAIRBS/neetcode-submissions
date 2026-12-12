class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[a] will store the minimum coins needed to make amount `a`.
        # Initialize all entries to `amount + 1` as an "infinity" sentinel (since at most
        # `amount` coins of value 1 could ever be needed).
        dp = [amount + 1] * (amount + 1)

        # Base case: 0 coins are needed to make an amount of 0.
        dp[0] = 0

        # Build solutions bottom-up for every target amount `a` from 1 up to `amount`.
        for a in range(1, amount + 1):
            # Try using each coin denomination `c` as the final coin for amount `a`.
            for c in coins:
                # Only valid if coin `c` does not exceed the current amount `a`.
                if a - c >= 0:
                    # Either keep the best coin count found so far for `a`, or use 1 coin `c`
                    # plus the optimal solution for the remaining amount `a - c`.
                    dp[a] = min(dp[a], 1 + dp[a - c])

        # If `dp[amount]` was never updated from the sentinel, no combination can form `amount`.
        return dp[amount] if dp[amount] != amount + 1 else -1