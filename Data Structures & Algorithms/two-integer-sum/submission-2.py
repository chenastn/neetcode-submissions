class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        notes:
        initially, we can brute force our solution by checking all combinations of a and b where a + b = target

        using a hashmap, we can store the values using {value : index} as our key value pair
        as we iterate through the hashmap, we can store the algebraic manipulation of
        a + b = t --> t - a = b

        if we do not have the b value and iterate through the array, adding a values to the array
        we will eventually find the b value given that all possible a values are added and a solution exists

        note that we are returning indicies not values
        """
        m = {}

        for i, n in enumerate(nums):
            dif = target - n
            if dif in m:
                return [m[dif], i]
            m[n] = i