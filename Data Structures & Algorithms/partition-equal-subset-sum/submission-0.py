class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        # An odd sum cannot be split into two equal integer subsets.
        if total % 2 != 0:
            return False
        # Each subset must sum to half of the total sum.
        target = total // 2
        # Bit 0 is set to 1: a sum of 0 is always achievable (empty subset).
        # Bit k being 1 means subset sum k is reachable.
        dp = 1 << 0

        for num in nums:
            # Shifting dp left by `num` adds `num` to every previously reachable sum.
            # Bitwise OR (|=) keeps all old reachable sums and adds the new ones.
            # (Note: in Python, shifting can produce bits > target, which is safe
            # because we only inspect `target` at the end, though masking saves memory.)
            dp |= dp << num
        # Check if the `target`-th bit is 1 (meaning `target` is a valid subset sum).
        # If one subset sums to `target`, the remaining elements sum to `target` too.
        return (dp & (1 << target)) != 0