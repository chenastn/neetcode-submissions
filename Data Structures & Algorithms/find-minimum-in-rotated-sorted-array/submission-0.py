class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            m = (l + r) // 2

            if nums[m] < nums[r]:
                # the min is in the left side
                r = m
            else:
                # the min is in the right side
                l = m + 1

        return nums[l]