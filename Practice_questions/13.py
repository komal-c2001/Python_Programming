arr = [10, 20, 30, 40, 50]
K = 2

def leftShift(arr, K):
    arr1 = []
    for i in range(K, len(arr)):
        arr1.append(arr[i])
    for i in range(K):
        arr1.append(0)
    return arr1

print(leftShift(arr, K))