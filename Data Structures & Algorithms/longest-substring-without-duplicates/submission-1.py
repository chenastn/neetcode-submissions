class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        notes:
        brute force approach would be to iterate threough each substring and determine whether that substring contains duplicates
        this produces a bunch of unnecessary checks, we can get rid of these checks by stopping each time we have a duplicate

        logic flows as follows
        first we create a set for our window
        we can start with left being the 0th index
        then right being the 0th index iterating until the end of the string
        we check if index at r is in the set first,
        if so, then we can remove l and iterate it until we no longer have l's which are duplicates of r
        then we can add r to the set and determine the max string value found so far using max()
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