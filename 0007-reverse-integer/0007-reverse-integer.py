class Solution:
    def reverse(self, x: int) -> int:
        if x<0:
            sign=-1
            x=abs(x)
        else:
            sign=1
        rev=0
        while x>0:
            digit=x%10
            if rev > (2**31 - 1 - digit) // 10:
                return 0
            rev=rev*10+digit
            x=x//10
        return rev*sign
        

# class Solution:
#     def reverse(self, x: int) -> int:
#         sign = -1 if x < 0 else 1
#         n = abs(x)
#         r = 0

#         while n:
#             last = n % 10

#             if r > 214748364 or (r == 214748364 and last > 7):
#                 return 0

#             r = r * 10 + last
#             n //= 10

#         return r * sign
        