def Bublesort(nums):
    L=len(nums)
    c=0
    for j in range(L):
            swapped=False
            for i in range(L-1-j):
                c+=1
                if nums[i]<nums[i+1]:
                    nums[i], nums[i+1] = nums[i+1], nums[i]
                    swapped=True 
                print(c,1,i,nums)
            if not swapped:
               break
    return nums
nums = [5,4,3,1,2]
print(Bublesort(nums)) 