class Solution(object):
    def dailyTemperatures(self, temperatures):
       
       res = [0] * len(temperatures)
       stack = []

       for i, d in enumerate(temperatures):
           while stack and d > stack[-1][1]:
              stackT, stackD = stack.pop()
              res[stackT] = (i - stackT)
           stack.append([i,d])
       return res