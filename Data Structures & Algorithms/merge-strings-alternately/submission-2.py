class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        '''
        notes:
        we can iterate through the strings and alternate between adding one and the other,
        if we reach the end of the shorter string, we can simply append the other string onto return string
        '''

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