from collections import Counter

class Solution(object):
    def frequencySort(self, s):

        dic = Counter(s)

        result = "".join(
            ch * count for ch, count in dic.most_common()
        )

        return result