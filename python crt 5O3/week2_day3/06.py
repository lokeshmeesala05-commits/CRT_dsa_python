#maximum subarray
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr_sm=0
        max_sm=float(-inf)
        for i in nums:
            curr_sm+=i
            max_sm=max(max_sm,curr_sm)
            if(curr_sm<0):
                curr_sm=0
             
        return max_sm 