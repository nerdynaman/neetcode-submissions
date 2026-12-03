"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)

        maxMeetings = 0
        heap = []

        for i in intervals:
            while heap and i.start >= heap[0]:
                heapq.heappop(heap)

            heapq.heappush(heap, i.end)
            maxMeetings = max(maxMeetings, len(heap))
        
        return maxMeetings