#jump game2
class Solution:
    def jump(self, nums: list[int]) -> int:
        
        l=0
        r=0
        jumps=0
        while r<len(nums)-1:
            maxd=0
            for i in range(l,r+1):
                maxd=max(maxd,i+nums[i])
            l=r+1
            r=maxd
            jumps+=1

        return jumps