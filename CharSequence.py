def longest_unique(s):
    seen = {}      
    start = 0
    max_len = 0
    max_str = ""

    for end in range(len(s)):
        if s[end] in seen and seen[s[end]] >= start:

            start = seen[s[end]] + 1

        seen[s[end]] = end
        if end - start + 1 > max_len:
            max_len = end - start + 1
            max_str = s[start:end+1]

    return max_str, max_len

s = input("Enter string: ")
result, length = longest_unique(s)

print("Longest unique sequence:", result)
print("Length:", length)