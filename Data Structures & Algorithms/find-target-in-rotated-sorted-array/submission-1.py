class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        notes:
        we can do a binary seach using the middle index comparing the left and right bounds. using comparisons
        between the middle and boundaries gives us where the pivot (the wrap around index)
        """
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2

            if target == nums[mid]:
                return mid

            if nums[l] <= nums[mid]:
                if target > nums[mid] or target < nums[l]:
                    l = mid + 1
                else:
                    r = mid - 1
            else:
                if target < nums[mid] or target > nums[r]:
                    r = mid - 1
                else:
                    l = mid + 1

        return -1