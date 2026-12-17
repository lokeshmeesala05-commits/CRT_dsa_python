#sub set sum (recursion):
def q(t,i):
    if t==0:
        return True
    if t<0 or i>=n:
        return False
    return q(t-a[i],i+1) or q(t,i+1)

a=[2,3,7]
k=9
n=len(a)
print(q(k,0))    


# class Solution:
#     def isSubsetSum(self, arr: list[int], sum: int) -> bool:
#         # code here
#         def q(rem,i):
#             if rem==0:
#                 return True
#             if rem<0 or i>=len(arr):
#                 return False
#             return q(rem-arr[i],i+1) or q(rem,i+1)  
        
#         return q(sum,0)    
