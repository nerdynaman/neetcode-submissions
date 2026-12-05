class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])

        output = []

        for i in intervals:
            if output and output[-1][1] > i[0]:
                continue
            output.append(i)
            
        return len(intervals) - len(output)