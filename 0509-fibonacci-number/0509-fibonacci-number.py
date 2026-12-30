# class Solution(object):
#     def fib(self, n):

#       if n == 0:
#          return 0

#       if n == 1:
#          return 1

#       if n > 1:
#          return self.fib(n - 1) + self.fib(n - 2)

# Above is n^2 and below is n:

class Solution(object):
    def fib(self, n):

        a = 0
        b = 1

        for i in range(n):
            a, b = b, a + b

        return a