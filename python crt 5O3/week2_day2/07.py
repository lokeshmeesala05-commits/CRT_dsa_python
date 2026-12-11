#linear search
nums=[1,2,3,4,5,6]
k=9
for i in range(len(nums)):
    if k==nums[i]:
        print("key found at index:",i)
        break
else:
    print("key not found")    