class Solution(object):
    def majorityElement(self, nums):

        count1 = 0
        count2 = 0
        candidate1 = None
        candidate2 = None

        for i in nums:

            if i == candidate1:
                count1 += 1

            elif i == candidate2:
                count2 += 1

            elif count1 == 0:
                candidate1 = i
                count1 = 1

            elif count2 == 0:
                candidate2 = i
                count2 = 1

            else:
                count1 -= 1
                count2 -= 1

        result = []

        if nums.count(candidate1) > len(nums) // 3:
            result.append(candidate1)

        if candidate2 != candidate1 and nums.count(candidate2) > len(nums) // 3:
            result.append(candidate2)

        return result