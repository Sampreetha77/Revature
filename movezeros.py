arr = [0, 4, 0, 2, 7, 0, 9]

result = [x for x in arr if x != 0]
zeros = [x for x in arr if x == 0]

print(result + zeros)