#435. Non-overlapping Intervals
class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        prev_finish=intervals[0][1]
        cnt=0
        for i in range(1,len(intervals)):
            if intervals[i][0]>=prev_finish:
                prev_finish=intervals[i][1]
            else:
                cnt+=1    
        return cnt    