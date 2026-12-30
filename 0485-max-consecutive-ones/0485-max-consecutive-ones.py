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


# -------- less variable same time ----------
# class Solution:
#     def findMaxConsecutiveOnes(self, nums):
#         cnt = 0
#         maxx = 0

#         for num in nums:
#             if num == 1:
#                 cnt += 1
#             else:
#                 maxx = max(maxx, cnt)
#                 cnt = 0

#         return max(maxx, cnt)