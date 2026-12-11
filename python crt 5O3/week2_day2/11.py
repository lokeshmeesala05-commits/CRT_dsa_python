#first occurence and last occurence

#first occurence
def firstOccurence(nums,target):

    res=-1
    l=0
    h=len(nums)-1
    while(l<=h):
        m=l+(h-l)//2
        if(nums[m]==target):
            res=m
            h=m-1
        elif target<nums[m]:
            h=m-1
        else:
            l=m+1
    return res

#last occurence
def lastOccurence(nums,target):

    res=-1
    l=0
    h=len(nums)-1
    while(l<=h):
        m=l+(h-l)//2
        if(nums[m]==target):
            res=m
            l=m+1
        elif target<nums[m]:
            h=m-1
        else:
            l=m+1
    return res

nums=[1,3,5,5,5,5,6,7,8]
target=5
print(firstOccurence(nums,target))
print(lastOccurence(nums,target))