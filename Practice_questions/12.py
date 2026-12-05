arr = [2,5,1,3,4,7]
n = 3
def shuffleArray(arr,n):
    arr1 = []
    for i in range(len(arr)):
        arr1.append(arr[i])
        arr1.append(arr[n])
        n += 1
        if len(arr) == len(arr1):
            return arr1
print(shuffleArray(arr,n))