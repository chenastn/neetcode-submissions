class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
        notes:
        knowing that this is a one-lane road, when a car catches up to another car it is limited by that leading car's speed
        this means that the relative ordering of the cars will never change

        we can look at when the cars reach the destination individually. starting at our last car, if the car before it reaches
        the destination before or at the same time as the last car then it is a fleet. this allows us to delete the previous car.
        remember that this previous car will be limited by the speed of its leading car

        we start from the last car since when we are looking at previous cars, we need to see if the current car
        is limited by a leading car
        """
        pairs = [[p, s] for p, s in zip(position, speed)]
        stack = []
        
        for p, s in sorted(pairs)[::-1]: # gives reverse sorted order
            stack.append((target - p) / s) # this is decimal division

            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)



        