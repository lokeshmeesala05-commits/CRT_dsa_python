#lemonade change
class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five=0
        ten=0
        #twenty no need to increment cause we never give twenty as change
        for b in bills:
            if b==5:
                five+=1
            elif b==10:
                ten+=1
                if(five>=1):
                    five-=1
                else:
                    return False
            elif b==20:
                if (ten>=1 and five>=1):
                    ten-=1
                    five-=1
                elif five>=3:
                    five-=3
                else:
                    return False   
        return True  