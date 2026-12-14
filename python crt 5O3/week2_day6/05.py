#20. Valid Parentheses
class Solution:
    def isValid(self, s: str) -> bool:
        st=[]
        for i in s:
            if i=='(':
                st.append(')')
            elif i=='{':
                st.append('}')
            elif i=='[':
                st.append(']')
            else:
                if len(st)==0 or st[-1]!=i:
                    return False
                else:
                    st.pop()   
                                  
        return len(st)==0   