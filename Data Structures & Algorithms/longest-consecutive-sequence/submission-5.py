class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
        notes:

        we can convert the list to a set and determine for each num in nums,
        if there does not exist a (num - 1) in the set,
            then we chack check if that num has a num + 1, num + 2, num + 3, etc. counting these occurrences as they appear
        otherwise, if there exists a (num - 1)
            then we do not have to check for consecutive numbers as this will not be the start of a consecutive string
        '''
        s = set(nums)
        longest = 0

        if not nums:
            return 0

        for num in s:
            if num - 1 not in s:
                count = 1
                while num + count in s:
                    count += 1
                longest = max(count, longest)
                print(longest)
            else:
                count = 0
        
        return longest
