nums=input().split()
L=len(nums)
list2=[]
for i in range(1,L+1):
    list2.append(nums[L-i])
print(list2)
#print(nums)
#for i in range(L):
#    for j in range(i+1,L):
#        print(nums[i],nums[j])