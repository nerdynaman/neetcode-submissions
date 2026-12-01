class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freqDict = {}
        for i in tasks:
            if i in freqDict:
                freqDict[i] += 1
            else:
                freqDict[i] = 1
        
        tasksFreq = [(-value, key) for key, value in freqDict.items()]
        heapq.heapify(tasksFreq)        
        secondaryHeap = []

        cpuCycles = 0
        while tasksFreq or secondaryHeap:
            cpuCycles += 1
            if secondaryHeap and secondaryHeap[0][0] <= cpuCycles:
                heapq.heappush(tasksFreq, heapq.heappop(secondaryHeap)[1])    
            if tasksFreq:
                maxFreqTask = heapq.heappop(tasksFreq)
            else:
                cpuCycles += secondaryHeap[0][0]-cpuCycles-1 if secondaryHeap and not tasksFreq else 0 
                continue
            if -maxFreqTask[0] > 1:
                maxFreqTask = (maxFreqTask[0]+1, maxFreqTask[1])
                pendingTask = (cpuCycles+n+1, maxFreqTask)
                heapq.heappush(secondaryHeap, pendingTask)
        
        return cpuCycles