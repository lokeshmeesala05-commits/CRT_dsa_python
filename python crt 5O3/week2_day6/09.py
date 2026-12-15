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


#gfg : previous smaller element:
class Solution:
	def prevSmaller(self, arr):
		st=[]
		res=[-1]*len(arr)
		for i in range(len(arr)-1,-1,-1):
		    while st and arr[i]<arr[st[-1]]:
		        res[st[-1]]=arr[i]
		        st.pop()
		    st.append(i)
		return res  
