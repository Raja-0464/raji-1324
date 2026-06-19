def selection_sort(arr):
    n=len(arr)
    for i in range(n-1):
        min_idx=i
        for j in range(1+1,n):
            if arr[j] < arr[min_idx]:
               min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    return arr
nums = [5,4,3,1,2]
print(selection_sort(nums))
