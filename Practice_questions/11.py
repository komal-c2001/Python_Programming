arr = [1,2,3,4,1,6,4,7,8]
freq = {}
for i in arr:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
sum = 0
for i in freq:
    if freq[i] == 1:
        sum += i
print("Sum of unique Elements : ",sum)