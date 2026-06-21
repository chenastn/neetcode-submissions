class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        notes:
        determining the max water stored at an index follows this logic,
        if the height[i] >= max(height[i - 1], height[i + 1]) OR if we are at either end of the array: water == 0
        if the height[i] < max(height[i - 1], height[i + 1]): water == min(height[i - 1], height[i + 1])
        --> must take into consideration the case that we have a big well like in example 1
        we can take this notion into consideration by using left and right maximun value arrays
        notice that the maximum water we can store at a given index is the minimum value between its 
        maximum height to its left or right minus the height itself --> this solution is o(3n) time and o(3n) space

        optimization:
        we can optimize this using a left and right pointer approach,
        we can keep track of the maximum left and right values as we iterate through the array.
        this allows us to access them simultaneously as we access the water value of a given index
        the water height at a given index formula is the same

        which pointer do we shift first? the one that has the smaller max value.
        this ensures that the bottleneck (minimum value) is the updated value

        remember to take care of the edge case of when the height array is empty
        '''
        if not height:
            return 0

        l, r = 0, len(height) - 1
        max_left, max_right = height[l], height[r]
        water = 0

        while l < r:
            if max_left < max_right:
                l += 1
                # the ordering of the next two lines makes it so that we do not have to check for negative water values,
                # this is because we are calculating the max value before making the water calculation
                max_left = max(max_left, height[l]) 
                water += max_left - height[l]
            else:
                r -= 1
                max_right = max(max_right, height[r])
                water += max_right - height[r]

        return water

        
