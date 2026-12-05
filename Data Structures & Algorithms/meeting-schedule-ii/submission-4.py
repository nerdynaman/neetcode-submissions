"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) < 2:
            return len(intervals)
        intervals.sort(key=lambda x: x.start)
        startTimes = [i.start for i in intervals]
        intervals.sort(key=lambda x: x.end)
        endTimes = [i.end for i in intervals]

        # print(startTimes, endTimes)

        startCounter , endCounter, queriesCounter = 0, 0, 0
        maxConcurrent = 0
        concurrent = 0
        
        while startCounter < len(intervals) and endCounter < len(endTimes):

            while startCounter< len(startTimes) and startTimes[startCounter] < endTimes[endCounter]:
                concurrent += 1
                startCounter += 1
            
            maxConcurrent = max(concurrent, maxConcurrent)
            
            
            while endCounter< len(endTimes) and startCounter<len(startTimes) and endTimes[endCounter] <= startTimes[startCounter] :
                concurrent -= 1
                endCounter+=1
        return maxConcurrent


# SOLUTION2
        # intervals.sort(key=lambda x: x.start)

        # maxMeetings = 0
        # heap = []

        # for i in intervals:
        #     while heap and i.start >= heap[0]:
        #         heapq.heappop(heap)

        #     heapq.heappush(heap, i.end)
        #     maxMeetings = max(maxMeetings, len(heap))
        
        # return maxMeetings