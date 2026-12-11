# finding xor of 1 to n

def xor(n):
    if n%4==0:
        return n
    elif n%4==1:
        return 1
    elif n%4==2:
        return n+1
    elif n%4==3:
        return 0

n=int(input("enter number:"))
print(xor(n))    