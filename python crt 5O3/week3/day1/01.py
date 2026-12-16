#84. Largest Rectangle in Histogram
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        def next_small(ht):
            st=[]
            res=[len(ht)]*len(ht)
            for i in range(len(ht)-1,-1,-1):
                while st and ht[st[-1]]>=ht[i]:
                    st.pop()
                if st:
                    res[i]=st[-1]    
                st.append(i)
            return res

        mx_area=-1
        next_small=next_small(heights)
        
        #calculating prev_small and finding area both at once
        st=[]
        for i in range(len(heights)):
            while st and heights[st[-1]]>=heights[i]:
                st.pop()
            if st:
                prev_small=st[-1]
            else:
                prev_small=-1    
            area=heights[i]*(next_small[i]-prev_small-1)
            mx_area=max(mx_area,area)

            st.append(i)
            

        return mx_area 
