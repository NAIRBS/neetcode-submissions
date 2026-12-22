class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # Map each achievable running sum to how many ways we can reach it.
        # Before processing any numbers, there is 1 way (using nothing) to get sum 0.
        dp = defaultdict(int)
        dp[0] = 1

        # Process each number one at a time, expanding every sum from the previous step.
        for num in nums:
            # Build a fresh map for this step so updates don't interfere mid-iteration.
            next_dp = defaultdict(int)

            for total, count in dp.items():
                # Choosing +num adds num to total via all `count` existing paths.
                next_dp[total + num] += count
                # Choosing -num subtracts num from total via all `count` existing paths.
                next_dp[total - num] += count

            # Advance dp to the sums and counts after including num.
            dp = next_dp

        # Return the number of ways to hit `target` after considering all numbers.
        return dp[target]