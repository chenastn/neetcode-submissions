class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        """
        notes:
        we can sort the intervals by their start time, then iterate through checking if the
        start time is greater than the next end time
        """
        intervals.sort(key=lambda interval:interval.start)

        for i in range(1, len(intervals)):
            if intervals[i - 1].end > intervals[i].start:
                return False

        return True