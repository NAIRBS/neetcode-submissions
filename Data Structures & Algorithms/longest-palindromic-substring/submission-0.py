class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s: return ""
        start, max_len = 0, 1

        def expand(left: int, right: int) -> None:
            nonlocal start, max_len
            while left >= 0 and right < len(s) and s[left] == s[right]:
                curr_len = right - left + 1
                if curr_len > max_len:
                    start = left
                    max_len = curr_len
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)      # Odd length
            expand(i, i + 1)  # Even length

        return s[start : start + max_len]