#Top K Frequent Elements
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        res=[]
        for v in nums:
            d[v]=d.get(v,0)+1
        for _ in range(k):
            mx_freq=0
            mx_el=0
            for k,v in d.items():
                if v > mx_freq:
                    mx_freq=v
                    mx_el=k
            res.append(mx_el)
            d[mx_el]=0        
        return res