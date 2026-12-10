
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l=0
        h=len(nums)-1
        while(l<=h):
            m=l+(h-l)//2
            if(nums[m]==target):
                return m
            elif target<nums[m]:
                h=m-1
            else:
                l=m+1
        return l   