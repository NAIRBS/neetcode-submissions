class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[a] will track the number of combinations that sum to amount `a`
        dp = [0] * (amount + 1)
        # Base case: there is 1 way to make amount 0 (using no coins)
        dp[0] = 1

        # Process one coin at a time so each combination is counted once
        for coin in coins:
            # Start at `coin` since any sub-amount `a < coin` cannot use this coin
            for a in range(coin, amount + 1):
                # Add combinations that form `a - coin` and append `coin`
                dp[a] += dp[a - coin]

        return dp[amount]