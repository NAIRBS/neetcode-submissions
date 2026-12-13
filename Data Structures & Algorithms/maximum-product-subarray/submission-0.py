class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]  # Start with first element as best product so far
        curMin, curMax = 1, 1  # Track min and max subarray products ending at previous index
        for num in nums:
            tmp = curMax * num  # Save old curMax * num before curMax changes
            curMax = max(num * curMax, num * curMin, num)  # Best product ending at num
            curMin = min(tmp, num * curMin, num)  # Smallest product ending at num
            res = max(res, curMax)  # Update global max product
        return res  # Return max subarray product