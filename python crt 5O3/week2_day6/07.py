#496. Next Greater Element I
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st=[]
        dict={}
        res=[]
        for i in nums2:
            while st and i>st[-1]:
                dict[st[-1]]=i
                st.pop()
            st.append(i)
        while(len(st)!=0):
            dict[st[-1]]=-1
            st.pop()
        for i in nums1:
            res.append(dict[i])
        return res    
