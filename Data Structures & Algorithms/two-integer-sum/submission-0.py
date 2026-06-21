class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Iterate through each possible pair of numbers in the list
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                # Check if the current pair sums to the target
                if nums[i] + nums[j] == target:
                    # Return the indices of the pair
                    return [i, j]
