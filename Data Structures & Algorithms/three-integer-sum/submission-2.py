class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        notes:
        we need to find three indicies of nums that sum to 0, we cannot have duplicate indicies in out solution space
        brute force intial approach is to brute force using a triple nested loop, this gives all combinations of nums and tests them for correctness
        this does not account for duplicate values

        when starting with some value a, we can reduce this probelm down to two sum,
        recall that we can do two sum but mapping the values to indicies of our array
        we then iterate through the array to find the difference between target - number

        also recall the problem two sum II, in this problem we are given a sorted array
        using the fact that the array was sorted, we could simply use a two pointer approach
        moving our left and right pointers depending on the comparison of magnitute between the sum of left, right, and target
        
        our approach will take ideas from both of these implementations, let a + b + c = target, first we will sort the array
        --> o(nlogn) time
        using the sorted array, we can ititally loop thorugh the first a values, --> o(n)
        then we can reduce the probelm down to two sum to find the b and c values that equal target - a - b = c --> o(n) nested within our first loop
        --> o(n^2) time
        this reduces our time complexity down to o(nlogn) + o(n^2) = o(n^2)
        """
        ret = []
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0: break
            if i > 0 and nums[i - 1] == a: continue

            l, r = i + 1, len(nums) - 1

            while l < r:
                three_sum = a + nums[l] + nums[r]
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    ret.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

        return ret
