n = 13464987139
def countFreq(n):
    count = [0] * 10
    n = str(n)
    for i in n:
        count[int(i)] += 1
    return count
print("Count Frequency of each digit = ",countFreq(n))