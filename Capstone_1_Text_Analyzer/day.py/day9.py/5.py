nums = [1, 2, 0, 4, 3]
def split(nums):
    if len(nums)<=1:
        return nums
    L = len(nums)
    Left=nums[:L//2] 
    Right=nums[L//2:]
    print(split(Left),split(Right))
    return nums
split(nums)