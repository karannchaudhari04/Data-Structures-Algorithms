def runningSum(arr):
    for i in range(1, len(arr)):
        arr[i] = arr[i] + arr[i-1]
    return arr


arr = [2,4,6,8,10,12,14]
print(runningSum(arr))