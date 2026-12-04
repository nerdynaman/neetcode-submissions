
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals:
            return [newInterval]

        intervals.sort(key=lambda x: x[0])
        output = []
        for i in range(len(intervals)):
            if intervals[i][1] >= newInterval[0]:
                break
            output.append(intervals[i])

        if len(output) == len(intervals):
            output.append(newInterval)
            return output

        newEnd = newInterval[1] if i< len(intervals) and newInterval[1] < intervals[i][0] else max(intervals[i][1], newInterval[1]) 
        output.append([min(intervals[i][0], newInterval[0]), newEnd])


        for j in range(i, len(intervals)):
            if output and output[-1][1] >= intervals[j][0]:
                output[-1][1] = max(output[-1][1], intervals[j][1])
                continue
            output.append(intervals[j])
        return output