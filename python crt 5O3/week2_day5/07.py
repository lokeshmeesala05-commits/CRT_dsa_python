#check whether ith bit is set bit or not for a given no.
n=int(input("enter no:"))
i=int(input("enter bit no:"))
while i>1:
    n=n>>1
    i-=1
if n&1==1:
    print("yes")
else:
    print("no")        

#or

n = int(input("enter no:"))
i = int(input("enter bit no:"))

if (n >> i-1) & 1 == 1:
    print("yes")
else:
    print("no")

#or
n = int(input("enter no:"))
i = int(input("enter bit no:"))

if n & (1<<i-1) != 0:
    print("yes")
else:
    print("no")
