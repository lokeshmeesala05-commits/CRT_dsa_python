#amstrong no.

n=153    #n=1634
t=n
given=n
cnt=0
while(n>0):
    n=n//10
    cnt+=1
sm=0
while(t>0):
    r=t%10
    sm+=r**cnt
    t=t//10
if sm==given:
    print("amstrong")
else:
    print("not an amstrong")           
    
