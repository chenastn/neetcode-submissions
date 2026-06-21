class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        notes:
        we can start with two pointers on the boundaries of our container
        we want to find the tallest left and right walls of our container
        notice that area = min(left, right) * (right - left) --> this corresponds with length * width
        we can slowly shrink our window measuring the heights at different points keeping track of a maximum area
        '''
        l, r = 0, len(heights) - 1
        area = 0
        ret = 0

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            ret = max(area, ret)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        return ret