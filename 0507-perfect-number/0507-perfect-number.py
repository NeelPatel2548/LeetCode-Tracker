# We don't need to check every number from 1 to num-1. We only need to check up to the square root of num.

class Solution(object):
    def checkPerfectNumber(self, num):
        if num <= 1:
            return False

        total = 1

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                total += i

                if i != num // i:
                    total += num // i

        return total == num