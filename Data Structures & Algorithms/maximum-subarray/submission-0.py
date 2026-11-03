class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        currSum = 0
        maxSum = float('-inf')
        l = 0
        r = 0

        while r < len(nums):
            currSum += nums[r]

            if currSum > maxSum:
                maxSum = currSum
            
            if currSum <= maxSum and currSum < 0:
                currSum = 0
                l = r
            
            r += 1
        
        return maxSum

            
            

        