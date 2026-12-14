class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp[i] = True if substring s[i:] can be segmented into valid dictionary words
        dp = [False] * (len(s) + 1)
        # Base case: empty suffix s[len(s):] is trivially valid
        dp[len(s)] = True

        # Iterate backwards from the last character index down to 0
        for i in range(len(s) - 1, -1, -1):
            # Try matching each word in the dictionary starting at index i
            for w in wordDict:
                # Ensure word fits within s and matches the slice starting at i
                if (i + len(w)) <= len(s) and s[i:i + len(w)] == w:
                    # s[i:] is valid if the remaining suffix s[i + len(w):] is valid
                    dp[i] = dp[i + len(w)]
                # Stop checking other words once we find a valid segmentation from i
                if dp[i]:
                    break

        # True if the entire string s[0:] can be segmented
        return dp[0]