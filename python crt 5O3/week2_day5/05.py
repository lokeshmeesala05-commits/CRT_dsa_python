#count of set(1) bits:
def hammingWeight(self, n: int) -> int:
        c=0
        while n>0:
            n=n&(n-1)
            c+=1
        return c 

#or
class Solution:
    def hammingWeight(self, n: int) -> int:
        s=str(bin(n))
        c=s.count('1')
        return c