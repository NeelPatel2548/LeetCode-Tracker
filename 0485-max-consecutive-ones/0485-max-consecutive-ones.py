class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        left, right = 0,0

        if not nums:
            return 0
                    
        res = 0
        while right < len(nums):

            if nums[right] == 1:
                right += 1
                res = max(res, right - left)
            else:
                right += 1
                left = right
        
        return res 