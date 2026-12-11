#693. Binary Number with Alternating Bits
class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        res=n^(n>>1)
        return res&(res+1)==0