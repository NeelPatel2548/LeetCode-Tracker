class Solution(object):
    def isIsomorphic(self, s, t):

        has = {}
        tas = {}

        for i in range(len(s)):

            if s[i] in has and has[s[i]] != t[i]:
                return False

            if t[i] in tas and tas[t[i]] != s[i]:
                return False

            has[s[i]] = t[i]
            tas[t[i]] = s[i]

        return True