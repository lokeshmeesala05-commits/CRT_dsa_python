#binary search
nums=[2,5,6,9,11,12,14,15]
k=14

l=0
h=len(nums)-1
found=False
while(l<=h):
    m=l+ (h-l)//2
    if(nums[m]==k):
        print("key found at index:",m)
        found=True
        break
    elif(k>nums[m]):
        l=m+1
    else:
        h=m-1
if not found:
    print("key not found")                