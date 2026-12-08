class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        currJump = 0 # the current "distance" that the current position has to jump has to reach the next goal
        searching = 0

        for i in range(len(nums)-2, -1, -1):
            currJump += 1

            if nums[i] >= currJump:
                currJump = 0
                searching = 0
        
        if currJump == 0:
            return True
        else:
            return False

            
        