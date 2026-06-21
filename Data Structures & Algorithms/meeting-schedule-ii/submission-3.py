"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        """
        notes:
        we can use the same intuition as merge intervals, but opposite
        if we see two meeting intervals to merge, they are instead going to happen on different days
        we are essentially trying to find the amount of overlapping meetings happening at once

        note that meeting start and end times are non-overlapping/non-inclusive
        so we can never have a tie, for example, [5, 10], [10, 20] are not overlapping

        algorithm:
        we can use two arrays to store the start and end times, along with a count of days
        we can start with looking at the first start time and the first end time with a two pointer approach, then we have two options:
            1. if the minimum value between the two is the start time, we know that a meeting has to start
               before the first meeting ends so we can increment the day count and look at the next start time
            2. if the minimum value between the two is the end time, we know that a meeting has to end
               before the first meeting starts so we can decrement the day count and look at the next end time
        once we reach the end of our start array, we can return the max day count reached (since our maximal day count values has already been reached)
        """
        starts = sorted([interval.start for interval in intervals])
        ends = sorted([interval.end for interval in intervals])
        count, result = 0, 0
        s, e = 0, 0

        while s < len(intervals):
            if starts[s] < ends[e]:
                count += 1
                s += 1
            else:
                count -= 1
                e += 1
            result = max(result, count)

        return result