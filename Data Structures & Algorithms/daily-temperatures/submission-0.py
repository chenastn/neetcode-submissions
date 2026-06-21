class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        notes:
        intially, we can brute force look through each index after our current index to see where
        the next highest temperature is

        more optimally, we can use a monotonic decreasing stack (not strictly decreasing, if two values are equal)
        we look at our input array, and add our current index to a stack. we can then look at the next index and pop
        previous entries based on whether that new index is greater than or equal to our previous entries
        """
        res = [0] * len(temperatures)
        stack = [] # [temp, index]

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackIdx = stack.pop()
                res[stackIdx] = (i - stackIdx)
            stack.append([t, i])
        
        return res