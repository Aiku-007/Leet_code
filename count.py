nums = [1, 2, 2, 3, 3, 3]
frequency = {}

for num in nums:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print(frequency)