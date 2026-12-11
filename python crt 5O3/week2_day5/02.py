#swap 2 no.s without temp var
a,b=map(int,input().split())
a=a+b
b=a-b
a=a-b
print("a:",a,"b:",b)

a,b=map(int,input().split())
a=a^b
b=a^b
a=a^b
print("a:",a,"b:",b)