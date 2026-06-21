class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        """
        notes:
        initial thoughts are any basic sorting algorithm
        brute force ideas are bubble sort, selection sort, insertion sort, etc.

        more efficient ideas are more advanced sorting algorithms like quick sort, heap sort
        """
        for i in range(len(nums) - 1):
            for j in range(i + 1, len(nums)):
                if nums[i] > nums[j]:
                    temp = nums[i]
                    nums[i] = nums[j]
                    nums[j] = temp


        