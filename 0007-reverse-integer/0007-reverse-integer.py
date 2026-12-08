class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        n = abs(x)
        r = 0

        while n:
            last = n % 10

            if r > 214748364 or (r == 214748364 and last > 7):
                return 0

            r = r * 10 + last
            n //= 10

        return r * sign
