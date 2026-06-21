class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n, m = len(word1), len(word2)
        r = []

        for i in range(min(n, m)):
            r.append(word1[i])
            n -= 1
            r.append(word2[i])
            m -= 1

        if n == 0:
            r.append(word2[len(word1):])
        elif m == 0:
            r.append(word1[len(word2):])

        return "".join(r)