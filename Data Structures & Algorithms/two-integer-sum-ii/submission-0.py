class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        notes:
        we can start with two pointers that inward based on a comparison of the target and a sum of our two indicies
        """
        l, r = 0, len(numbers) - 1

        while l < r:
            sum = numbers[l] + numbers[r]

            if sum > target:
                r -= 1
            elif sum < target:
                l += 1
            else:
                return [l + 1, r + 1]

        return []