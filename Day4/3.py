def Bublesort(nums):
    L=len(nums)
    c=0
    for i in range(L-1):
            swapped=False
            if nums[i] > nums[i+1]:
              nums[i], nums[i+1] = nums[i+1], nums[i]
              swapped=True 
              print(c,1,i,nums)
    return nums
nums = [5,4,3,1,2]
print(Bublesort(nums)) 