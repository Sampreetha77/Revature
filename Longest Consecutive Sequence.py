arr = [100, 4, 200, 1, 3, 2]

nums = set(arr)
maximum = 0

for num in nums:
    if num - 1 not in nums:
        count = 1

        while num + count in nums:
            count += 1

        maximum = max(maximum, count)

print(maximum)