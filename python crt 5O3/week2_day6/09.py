#gfg : next smaller element:
class Solution:
	def nextSmallerEle(self, nums):
	    # code here
      n = len(nums)
      ans = [-1] * n
      stack = []  # stores indices

      for i in range(n):
          while stack and nums[i] < nums[stack[-1]]:
              idx = stack.pop()
              ans[idx] = nums[i]
          stack.append(i)

      return ans
