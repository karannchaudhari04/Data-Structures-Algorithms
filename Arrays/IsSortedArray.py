def isSorted(arr):
    n = len(arr)
    for i in range(n-1):
        if arr[i] > arr[i+1]:
            return False

    return True

arr = [10,20,30,35,40,60]
print(isSorted(arr))