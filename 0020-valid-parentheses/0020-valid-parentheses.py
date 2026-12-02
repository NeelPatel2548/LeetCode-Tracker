class Solution:
    def isValid(self, s) -> bool:

        pair = {"(": ")", "{": "}", "[": "]"}

        stack = []

        for i in range(len(s)):

            if s[i] in pair.keys():
                stack.append(s[i])

            elif s[i] in pair.values():

                if not stack:
                    return False

                if s[i] == pair[stack.pop()]:
                    continue
                else:
                    return False

        return len(stack) == 0


print(Solution().isValid(s="()"))
