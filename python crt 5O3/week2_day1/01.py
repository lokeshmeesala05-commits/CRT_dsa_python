#highest freq element in the list:
l=list(map(int,input().split()))
d={}
for i in l:
  d[i]=d.get(i,0)+1
mx=float('-inf')
el=0
for k,v in d.items():
  if(v > mx):
    mx=v
    el=k
print(d)    
print("highest freq element:",el)  