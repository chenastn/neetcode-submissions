class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        notes:
        brute force approach would be to iterate threough each substring and determine whether that substring contains duplicates
        this produces a bunch of unnecessary checks, we can get rid of these checks by stopping each time we have a duplicate

        '''
        cs = set()
        l = 0
        ret = 0

        for r in range(len(s)):
            while s[r] in cs:
                cs.remove(s[l])
                l += 1
            cs.add(s[r])
            ret = max(ret, r - l + 1)

        return ret