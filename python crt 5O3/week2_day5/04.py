# find xor between a range left and right
def xor(n):
    if n%4==0:
        return n
    elif n%4==1:
        return 1
    elif n%4==2:
        return n+1
    elif n%4==3:
        return 0
l=int(input("enter l:"))
r=int(input("enter r:"))
a=xor(r)
b=xor(l-1)
print(a^b)    