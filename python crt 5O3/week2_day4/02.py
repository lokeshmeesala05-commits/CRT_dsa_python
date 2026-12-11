#maximum meetings in one room
class Solution:
    def maxMeetings(self, s, f):
        i=[]
        for k in range(len(s)):
            i.append(k+1)
            
        l=list(zip(s,f,i))
        l.sort(key=lambda x:x[1])
        res=[]
        res.append(l[0][2])
        prev_finish=l[0][1]
        for m in range(1,len(l)):
            if l[m][0]>prev_finish:
                prev_finish=l[m][1]
                res.append(l[m][2])
        res.sort()
        return res
        