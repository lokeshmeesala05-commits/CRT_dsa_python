#1544. Make The String Great
class Solution:
    def makeGood(self, s: str) -> str:
        st=[s[0]]
        for i in range(1,len(s)):    
            if st and s[i].swapcase()==st[-1]:
                st.pop()
            else:
                st.append(s[i])
        return "".join(st) 