class Solution(object):
    def missingNumber(self, nums):
        su = sum(nums)
        total = 0
        for i in range(len(nums) + 1):
            total = total + i

        return total - su