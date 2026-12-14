#844. Backspace String Compare
class Solution: 
    def backspaceCompare(self, s: str, t: str) -> bool:
        def fun(r):
            st=[]
            for i in r:
               if i=='#' and len(st)!=0:
                   st.pop()
               elif i!='#':
                   st.append(i)
            return "".join(st)
        return fun(s)==fun(t)  