#682. Baseball Game
class Solution:
    def calPoints(self, operations: list[str]) -> int:
        sym="CD+"
        st=[]
        for i in operations:
            if i in sym:
                if i=='+':
                    a=st[-1]
                    b=st[-2]
                    st.append(a+b)
                elif i=='C':
                    st.pop()
                elif i=='D':
                    st.append(st[-1]*2)
            else:
                st.append(int(i))
        return sum(st)  