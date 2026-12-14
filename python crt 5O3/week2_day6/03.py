#150. Evaluate Reverse Polish Notation
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st=[]
        op={'*','-','+','/'}
        for i in tokens:
            if i in op:
                b=st.pop()
                a=st.pop()
                if i=='+':
                    res=a+b
                elif i=='*':
                    res=a*b
                elif i=='-':
                    res=a-b
                elif i=='/':
                    res=int(a/b)
                st.append(res)
            else:
                st.append(int(i))                    
        return st[0]     