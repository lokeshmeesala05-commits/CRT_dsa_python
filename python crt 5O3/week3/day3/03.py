r=7
c=7
a=[[0 ,1, 0, 1, 0, 0, 1],
   [0, 1, 1, 1, 1, 1, 0],
   [0, 0, 1, 1, 0, 0, 1],
   [1, 1, 0, 1, 1, 1, 1],
   [1, 0, 0, 0, 1, 0, 1],
   [0, 1, 0, 1, 0, 1, 0],
   [0, 1, 1, 1, 0, 0, 1]
  ] 
# for i in range(7):
#     b=list(map(int,input().split()))
#     a.append(b)
def solve(i,j):
    if i>=r or j>=c or i<0 or j<0 or a[i][j]==0:
        return

    a[i][j]=0
    solve(i-1,j)
    solve(i,j-1)
    solve(i+1,j)
    solve(i,j+1)    

solve(3,6)
cnt=0
for i in range(r):
    for j in range(c):
        if a[i][j]==1:
            cnt+=1
print(cnt)            