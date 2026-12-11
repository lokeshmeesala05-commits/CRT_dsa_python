class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cnt=0
        candidate=-1
        for i in nums:
            if cnt==0:
                candidate=i
            if i==candidate:
                cnt+=1 
            else:
                cnt-=1
        return candidate                   
