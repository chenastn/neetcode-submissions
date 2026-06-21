class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        """
        notes:
        we should binary search this since we want o(logn) time
        know that any adjacent elements in the array are not equal
        this allows us to simply compare with adjacent neighbors
        any endpoint values are greater than its nonexistant out of bounds neighbors
        this binary search does not split our subproblem,
        rather we look if there is a larger value to the right of our index we will explore that area of the array

        example:
        nums = [2, 5, 1, 2, 6, 7, 5]
        l, r = 0, 6

        while l < r: --> 0 < 6
            m = (l + r) >> 1 ==> 3
            if nums[3] > nums[3 + 1]: --> 2 > 6 FALSE
                so, l = 3 + 1
        
        while l < r: --> 4 < 6
            m = (l + r) >> 1 ==> 5
            if nums[5] > nums[5 + 1]: --> 7 > 5 TRUE
                so, r = 5

        while l < r: --> 4 < 5
            m = (l + r) >> 1 ==> 4
            if nums[4] > nums[4 + 1]: --> 6 > 7 FALSE
                so, l = 4 + 1

        while l < r: --> 5 < 5 FALSE

        return l = 5

        """
        l, r = 0, len(nums) - 1

        while l < r:
            m = (l + r) // 2
            if nums[m] <= nums[m + 1]:
                l = m + 1
            else:
                r = m

        return l