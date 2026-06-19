nums=list(map(int,input().split()))
for i in range(len(nums)):
    if i * i < len(nums):
      nums[i*i]=nums[i*i]**2
    print(nums)