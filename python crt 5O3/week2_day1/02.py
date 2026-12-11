#second highest freq element
l=list(map(int,input().split()))
d={}
for i in l:
  d[i]=d.get(i,0)+1
  print(d)
mx1=float('-inf')
mx2=float('-inf')
el1=0
el2=0
for k,v in d.items():
  if(v > mx1):
    mx2=mx1
    el2=el1
    mx1=v
    el1=k
  elif(v>mx2  and v!=mx1):
    mx2=v
    el2=k
print(d)    
print(" 2nd highest freq element:",el2) 