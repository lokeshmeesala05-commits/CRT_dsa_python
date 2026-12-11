
#Longest Harmonious Subsequence
class Solution:
    def findLHS(self, nums: list[int]) -> int:
        d={}
        mx=0
        for i in nums:
            d[i]=d.get(i,0)+1
        for i in d:
            if i+1 in d:
                mx=max(mx,d[i]+d[i+1])
        return mx 