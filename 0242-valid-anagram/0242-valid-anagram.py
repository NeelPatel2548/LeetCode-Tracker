class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):          # different lengths can never match
            return False
        di = {}
        for a, b in zip(s, t):
            di[a] = di.get(a, 0) + 1  # letter from s
            di[b] = di.get(b, 0) - 1  # letter from t
        return all(v == 0 for v in di.values())
        