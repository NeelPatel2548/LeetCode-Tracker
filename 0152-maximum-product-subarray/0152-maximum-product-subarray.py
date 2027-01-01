class Solution:
    def maxProduct(self, nums):
        n = len(nums)
        prefix = 1
        suffix = 1
        ans = nums[0]

        for i in range(0, n):

            if prefix == 0:
                prefix = 1

            if suffix == 0:
                suffix = 1

            prefix = prefix * nums[i]
            suffix = suffix * nums[n-1-i]

            ans = max(ans, prefix, suffix)

        return ans