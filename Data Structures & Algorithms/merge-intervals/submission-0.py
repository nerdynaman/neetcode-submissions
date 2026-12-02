class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        if len(intervals) < 2:
            return intervals
        
        output = []
        for i in range(len(intervals)):
            if output and intervals[i][0] <= output[-1][1]:
                output[-1][1] = max(intervals[i][1], output[-1][1])
                continue
            
            output.append(intervals[i])

        return output
            