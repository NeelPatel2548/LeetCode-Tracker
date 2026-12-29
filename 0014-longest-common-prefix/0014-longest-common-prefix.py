class Solution(object):
    def longestCommonPrefix(self, strs):

        if not strs:
            return ""

        res = ""

        for i in range(len(min(strs, key=len))):

            char = strs[0][i]

            for word in strs:
                if word[i] != char:
                    return res

            res += char

        return res