#39. combination sum:  
def solve(i,rem):
    if rem==0:
        res.append(com.copy())
        return
    if rem<0:
        return    
    for k in range(i,len(candidates)):
        if candidates[i]>rem:
            break
        com.append(candidates[k])
        solve(k,rem-candidates[k])
        com.pop()    

res=[]
com=[]
candidates=[2,3,4]
target=7
solve(0,target)
print(res)

