def Bublesort(nums):
    L=len(nums)
    for i in range(L-1):
            if nums[i] > nums[i+1]:
               nums[i], nums[i+1] = nums[i+1], nums[i]
    return nums
nums = [5,4,3,1,2]
print(Bublesort(nums)) 