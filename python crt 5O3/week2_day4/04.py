#merge intervals
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x:x[0])
        res=[]
        prev_start=intervals[0][0]
        prev_finish=intervals[0][1]
        for i in range(1,len(intervals)):
            if intervals[i][0]<=prev_finish:
                prev_finish=max(prev_finish,intervals[i][1])
            else:    
                res.append([prev_start,prev_finish])
                prev_start=intervals[i][0]  
                prev_finish=intervals[i][1]
        res.append([prev_start,prev_finish])

        return res