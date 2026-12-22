arr = [2, 1, 5, 1, 3, 2]
k = 3

current = sum(arr[:k])
maximum = current

for i in range(k, len(arr)):
    current += arr[i] - arr[i-k]
    maximum = max(maximum, current)

print(maximum)