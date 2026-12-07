class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub, curSum = nums[0], 0 # Kadane Algo
        for num in nums:
            if curSum < 0:
                curSum = 0 # Running sum negative so reset to new subarray
            curSum += num # Add to current subarray
            maxSub = max(maxSub, curSum) # Find largest subarray
        return maxSub