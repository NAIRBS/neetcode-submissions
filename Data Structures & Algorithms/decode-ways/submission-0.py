class Solution:
    def numDecodings(self, s: str) -> int:
        # dp: ways to decode starting at current index i
        # dp1: ways to decode starting at i + 1 (base case: empty suffix = 1)
        # dp2: ways to decode starting at i + 2
        dp = dp2 = 0
        dp1 = 1

        # Iterate backward from the end of the string to index 0
        for i in range(len(s) - 1, -1, -1):
            # '0' cannot be decoded as a single digit
            if s[i] == "0":
                dp = 0
            else:
                # Single-digit decode: inherit ways from the next index (i + 1)
                dp = dp1

            # Two-digit decode: check if s[i:i+2] forms a valid number between 10 and 26
            if i + 1 < len(s) and (s[i] == "1" or s[i] == "2" and s[i + 1] in "0123456"):
                dp += dp2  # Add ways from i + 2

            # Shift DP states left for the next iteration (i - 1)
            dp, dp1, dp2 = 0, dp, dp1

        # After i = 0, the final answer has shifted into dp1
        return dp1