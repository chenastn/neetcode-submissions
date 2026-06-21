class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        '''
        notes:
        initial thoughts are to use a hash set and iterate over nums to check if it is already in the hash set
        if is not in the hash set, we will add it
        if it is already in the hash set, we can remove it from the hash set
        --> this requires o(n) time and o(n) space

        optimization:
        with knowledge of bitwise operations we can use the XOR operations,
        when we XOR two identical integers, they cancel out to zero
        we can XOR the array with itself, and the number that remains will be left
        XOR is associative and commutative so the order of XORing nums does not matter,
        the final output will always be the individual value regardless of ordering of XORs
        '''
        r = 0
        for num in nums:
            r = num ^ r
        return r