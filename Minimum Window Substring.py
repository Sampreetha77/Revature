from collections import Counter

s = "ADOBECODEBANC"
t = "ABC"

need = Counter(t)
window = {}

left = 0
formed = 0
required = len(need)

minimum = float('inf')
start = 0

for right in range(len(s)):
    ch = s[right]
    window[ch] = window.get(ch, 0) + 1

    if ch in need and window[ch] == need[ch]:
        formed += 1

    while formed == required:
        if right - left + 1 < minimum:
            minimum = right - left + 1
            start = left

        char = s[left]
        window[char] -= 1

        if char in need and window[char] < need[char]:
            formed -= 1

        left += 1

print(s[start:start + minimum] if minimum != float('inf') else "")