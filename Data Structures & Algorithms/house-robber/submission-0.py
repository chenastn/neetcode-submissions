class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        given an array of ints representing houses
        ex: 1, 2, 3, 1

        we cannot rob two adjacent houses, so we have two decisions for each index
        we can rob the current house along with the next next house, or we can rob the next house

        we only need to maintain the maxes of the last two houses we can rob from,
        we can initialize these as 0 since an empty subarray will simply return 0 anyways

        we can say r2 is the directly previous house we can rob, r1 is the one before r2
        ie. [r1, r2, n, n+1, n+2, ..., n+k] however note that r1 and r2 are not actually values of nums right now

        a more accurate representation would simply be
        nums: [n, n+1, n+2, ..., n+k]
        r1, r2 = 0, 0
        '''
        r1, r2 = 0, 0

        for house in nums:
            t = max(house + r1, r2)

            r1 = r2
            r2 = t

        return r2