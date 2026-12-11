#Koko Eating Bananas
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low=1
        high=max(piles)
        while(low<=high):
            m=low+(high-low)//2
            total=0
            for v in piles:
                total+=(v+(m-1))//m #ceil

            if total<=h:
                high=m-1
            else:
                low=m+1

        return low 