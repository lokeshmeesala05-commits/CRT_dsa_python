#minimum platforms
class Solution:
    def minPlatform(self, arr: list[int], dep: list[int]) -> int:
        if len(arr)==1 and len(dep)==1:
            return 1
        i=1
        j=0
        maxp=0
        p=1
        n=len(arr)
        arr.sort()
        dep.sort()
        while i<n and j<n:
            if arr[i]<=dep[j]:
                p+=1
                i+=1
            else:
                p-=1
                j+=1
            maxp=max(maxp,p)
        return maxp    